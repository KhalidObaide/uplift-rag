from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    generation_model: str


class IngestResponse(BaseModel):
    files: int
    chunks: int


class BenchmarkItem(BaseModel):
    question: str
    reference: str


class RunResponse(BaseModel):
    job_id: str
    status: str


class EvalRow(BaseModel):
    question: str
    reference: str
    closed_book: str
    closed_ok: bool
    open_book: str
    open_ok: bool
    top_source: str | None
    top_score: float | None


class EvalResult(BaseModel):
    n: int
    closed_book_accuracy: float
    open_book_accuracy: float
    uplift: float
    rows: list[EvalRow]


class JobStatus(BaseModel):
    status: str
    job_id: str
    result: EvalResult | None = None
    error: str | None = None
