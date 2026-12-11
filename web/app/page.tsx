import { apiBaseUrl } from "@/lib/api";

export default async function HomePage() {
  let apiStatus: "ok" | "unavailable" | "unknown";
  let apiBody: string;
  try {
    const res = await fetch(`${apiBaseUrl()}/health`, { cache: "no-store" });
    apiBody = await res.text();
    apiStatus = res.ok ? "ok" : "unavailable";
  } catch (err) {
    apiStatus = "unavailable";
    apiBody = String(err);
  }

  const apiBase = apiBaseUrl();

  return (
    <main className="container">
      <span className="badge">Foundation</span>
      <h1>Kuttaba</h1>
      <p>
        Multi-platform Quran reading and Tahfidz. Responsive web, Flutter mobile, one
        FastAPI backend, PostgreSQL.
      </p>

      <div className="card">
        <h2 style={{ fontSize: "1.25rem", marginTop: 0 }}>API status</h2>
        <p className="status">
          <strong style={{ color: apiStatus === "ok" ? "#166534" : "#b91c1c" }}>
            {apiStatus === "ok" ? "reachable" : "unreachable"}
          </strong>{" "}
          @ {apiBase}
        </p>
        {apiStatus === "ok" ? (
          <pre style={{ whiteSpace: "pre-wrap", fontSize: "0.85rem", color: "#2b3b36" }}>
            {apiBody}
          </pre>
        ) : (
          <pre style={{ whiteSpace: "pre-wrap", fontSize: "0.85rem", color: "#7f1d1d" }}>
            {apiBody}
          </pre>
        )}
        <p style={{ marginTop: "0.75rem", fontSize: "0.9rem" }}>
          Try the API docs at{" "}
          <a href={`${apiBase}/docs`} target="_blank" rel="noreferrer">
            {apiBase}/docs
          </a>
        </p>
      </div>

      <div className="card">
        <h2 style={{ fontSize: "1.25rem", marginTop: 0 }}>Stack</h2>
        <ul style={{ paddingLeft: "1.25rem" }}>
          <li>Web: Next.js 14 + TypeScript (App Router)</li>
          <li>API: FastAPI + SQLAlchemy + PostgreSQL (via Docker service hostname <code>db</code>)</li>
          <li>Mobile: Flutter (runs on host; not in Docker)</li>
        </ul>
      </div>
    </main>
  );
}
