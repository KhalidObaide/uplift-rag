from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from rq import Retry
from rq.job import Job

from .benchmark import BENCHMARK
from .config import get_settings
from .ingest import ingest
from .schemas import (
    BenchmarkItem,
    EvalResult,
    HealthResponse,
    IngestResponse,
    JobStatus,
    RunResponse,
)
from .worker import get_queue

app = FastAPI(title="Retrieval Uplift RAG Benchmark")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", generation_model=get_settings().generation_model)


@app.post("/ingest", response_model=IngestResponse)
def run_ingest() -> IngestResponse:
    return IngestResponse(**ingest())


@app.get("/benchmark", response_model=list[BenchmarkItem])
def get_benchmark() -> list[BenchmarkItem]:
    return [BenchmarkItem(**item) for item in BENCHMARK]


@app.post("/eval/run", response_model=RunResponse)
def run_eval() -> RunResponse:
    job = get_queue().enqueue("app.evaluation.run_evaluation", retry=Retry(max=2))
    return RunResponse(job_id=job.id, status=job.get_status())


@app.get("/eval/{job_id}", response_model=JobStatus)
def eval_status(job_id: str) -> JobStatus:
    try:
        job = Job.fetch(job_id, connection=get_queue().connection)
    except Exception:
        return JobStatus(job_id=job_id, status="not_found")

    status = job.get_status()
    result = EvalResult(**job.result) if status == "finished" and job.result else None
    error = job.exc_info if status == "failed" else None
    return JobStatus(job_id=job_id, status=status, result=result, error=error)
