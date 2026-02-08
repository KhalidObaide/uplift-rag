const API_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

export interface IngestResult {
  files: number;
  chunks: number;
}

export interface EvalRow {
  question: string;
  reference: string;
  closed_book: string;
  closed_ok: boolean;
  open_book: string;
  open_ok: boolean;
  top_source: string | null;
  top_score: number | null;
}

export interface EvalResult {
  n: number;
  closed_book_accuracy: number;
  open_book_accuracy: number;
  uplift: number;
  rows: EvalRow[];
}

export interface JobStatus {
  job_id: string;
  status: "queued" | "started" | "finished" | "failed" | "not_found";
  result: EvalResult | null;
  error: string | null;
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${API_URL}${path}`, init);
  if (!res.ok) throw new Error(`${res.status} ${res.statusText}`);
  return res.json() as Promise<T>;
}

export const ingest = () => request<IngestResult>("/ingest", { method: "POST" });
export const runEval = () =>
  request<{ job_id: string; status: string }>("/eval/run", { method: "POST" });
export const getJob = (jobId: string) => request<JobStatus>(`/eval/${jobId}`);
