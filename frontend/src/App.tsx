import { useEffect, useRef, useState } from "react";
import {
  EvalResult,
  IngestResult,
  JobStatus,
  getJob,
  ingest,
  runEval,
} from "./api";

const POLL_MS = 1500;
const pct = (x: number) => `${Math.round(x * 100)}%`;

export default function App() {
  const [ingesting, setIngesting] = useState(false);
  const [ingestResult, setIngestResult] = useState<IngestResult | null>(null);

  const [jobId, setJobId] = useState<string | null>(null);
  const [status, setStatus] = useState<JobStatus["status"] | null>(null);
  const [result, setResult] = useState<EvalResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  const timer = useRef<number | null>(null);

  const running = status === "queued" || status === "started";

  useEffect(() => {
    if (!jobId || !running) return;
    timer.current = window.setInterval(async () => {
      try {
        const job = await getJob(jobId);
        setStatus(job.status);
        if (job.status === "finished") setResult(job.result);
        if (job.status === "failed") setError(job.error ?? "Job failed");
      } catch (e) {
        setError(String(e));
      }
    }, POLL_MS);
    return () => {
      if (timer.current) window.clearInterval(timer.current);
    };
  }, [jobId, running]);

  async function handleIngest() {
    setError(null);
    setIngesting(true);
    try {
      setIngestResult(await ingest());
    } catch (e) {
      setError(String(e));
    } finally {
      setIngesting(false);
    }
  }

  async function handleRun() {
    setError(null);
    setResult(null);
    try {
      const { job_id } = await runEval();
      setJobId(job_id);
      setStatus("queued");
    } catch (e) {
      setError(String(e));
    }
  }

  return (
    <div className="page">
      <header>
        <h1>Retrieval Uplift</h1>
        <p className="tagline">
          How much better does <code>gpt-4o-mini</code> answer questions about the
          Paris&nbsp;2024 Olympics <em>with</em> retrieval than <em>without</em>?
        </p>
      </header>

      <section className="controls">
        <div className="control">
          <button onClick={handleIngest} disabled={ingesting}>
            {ingesting ? "Ingesting…" : "1 · Ingest corpus"}
          </button>
          {ingestResult && (
            <span className="hint">
              {ingestResult.files} files → {ingestResult.chunks} chunks embedded
            </span>
          )}
        </div>

        <div className="control">
          <button onClick={handleRun} disabled={running || !ingestResult}>
            {running ? "Evaluating…" : "2 · Run evaluation"}
          </button>
          {status && (
            <span className={`pill pill-${status}`}>{status}</span>
          )}
        </div>
      </section>

      {error && <div className="error">⚠ {error}</div>}

      {result && <Results result={result} />}

      <footer>
        Corpus: plain-text Wikipedia extracts (CC&#8209;BY&#8209;SA). Uplift =
        open-book accuracy − closed-book accuracy.
      </footer>
    </div>
  );
}

function Results({ result }: { result: EvalResult }) {
  const { closed_book_accuracy, open_book_accuracy, uplift } = result;
  return (
    <>
      <section className="headline">
        <Metric label="Closed-book" value={pct(closed_book_accuracy)} tone="cold" />
        <Metric label="With retrieval" value={pct(open_book_accuracy)} tone="warm" />
        <Metric label="Uplift" value={`+${pct(uplift)}`} tone="hero" />
      </section>

      <Chart closed={closed_book_accuracy} open={open_book_accuracy} />

      <section className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Question</th>
              <th>Closed-book answer</th>
              <th></th>
              <th>RAG answer</th>
              <th></th>
              <th>Top source</th>
              <th>Match</th>
            </tr>
          </thead>
          <tbody>
            {result.rows.map((row, i) => (
              <tr key={i}>
                <td className="q">{row.question}</td>
                <td className="a">{row.closed_book}</td>
                <td className={`mark ${row.closed_ok ? "ok" : "no"}`}>{row.closed_ok ? "✓" : "✗"}</td>
                <td className="a">{row.open_book}</td>
                <td className={`mark ${row.open_ok ? "ok" : "no"}`}>{row.open_ok ? "✓" : "✗"}</td>
                <td className="src">{row.top_source}</td>
                <td className="score">{row.top_score?.toFixed(2) ?? "—"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </>
  );
}

function Metric({ label, value, tone }: { label: string; value: string; tone: string }) {
  return (
    <div className={`metric metric-${tone}`}>
      <div className="metric-value">{value}</div>
      <div className="metric-label">{label}</div>
    </div>
  );
}

function Chart({ closed, open }: { closed: number; open: number }) {
  return (
    <section className="chart">
      <Bar label="Closed-book" value={closed} tone="cold" />
      <Bar label="With retrieval" value={open} tone="warm" />
    </section>
  );
}

function Bar({ label, value, tone }: { label: string; value: number; tone: string }) {
  return (
    <div className="bar-row">
      <span className="bar-label">{label}</span>
      <div className="bar-track">
        <div className={`bar-fill bar-${tone}`} style={{ width: pct(value) }}>
          <span>{pct(value)}</span>
        </div>
      </div>
    </div>
  );
}
