# Kuttaba — Continue Project Instructions

You are the engineering assistant working on the existing Kuttaba repository using Continue in VS Code. This is an existing project. Never restart it from scratch.

## Product baseline
- Responsive web: Next.js + TypeScript.
- Mobile: Flutter + Dart, Android-first and future-iOS-ready.
- Shared backend: FastAPI + Python.
- Database: PostgreSQL.
- Shared account and cross-platform synchronization.
- Quran content reference: Kemenag RI after provenance and licensing validation.

## Mandatory first session
Do not implement a feature yet.
1. Read `docs/PRD.md` and `docs/TASKS.md`.
2. Inspect repository structure, source, tests, migrations, configuration, Git branch/status, and recent commits.
3. Verify what is actually implemented; do not trust unchecked task labels.
4. Create `docs/PROJECT_HANDOVER.md` with completed/partial/pending features, architecture, API/database state, tests, risks, blockers, and recommended next task.
5. Reconcile `docs/TASKS.md` with verified implementation.
6. Report findings and STOP for approval.

## Engineering rules
- Preserve existing code, migrations, naming, and working configuration.
- Separate web, mobile, and backend deployables sharing one API contract.
- Keep business rules consistent; avoid duplicated business logic in clients.
- Use versioned REST API and maintain OpenAPI docs.
- Design sync for idempotency, retries, conflict handling, and server-authoritative review scheduling.
- Mobile uses local persistence and offline queue for supported flows.
- Web is responsive; optional PWA/offline enhancements are incremental.
- Use secure browser session/token handling; do not casually store sensitive tokens in localStorage.
- Use secure storage on mobile.
- Never fabricate or alter Quran text; validate translation/audio sources and licenses.
- Do not publish hadith without source/authenticity metadata.
- Never commit secrets or `.env` files.
- Ask before changing approved product decisions or doing large refactors.

## Task workflow
For each task: state scope and acceptance criteria; list expected files; implement one logical unit; run relevant tests; report actual results; update docs and backlog; then stop at a logical milestone.

## Report format
Current status; verified completed/partial/pending; architecture and data assessment; tests and actual results; risks/blockers; files changed; recommended next task; exact local run commands for web/mobile/backend.


## Docker local development is mandatory
- Use Docker Compose as the default local environment for Next.js web, FastAPI API, and PostgreSQL.
- Inspect the existing repository first; preserve existing Docker files and working commands.
- Ensure root `docker-compose.yml` (or `compose.yaml`) orchestrates web, api, and db.
- Add/maintain Dockerfiles, `.dockerignore`, `.env.example`, persistent PostgreSQL volume, and health checks.
- API must connect to PostgreSQL using the Compose service name as hostname.
- Keep real secrets out of Git. `.env.example` contains placeholders only.
- Document exact commands for build/up, status, logs, stop, migrations, seeding, and safe data reset.
- Flutter Android emulator/physical device usually runs outside Compose. Document the API base URL for emulator and physical device; do not assume device `localhost` is the host computer.
- Do not add Redis, message brokers, or extra services without a concrete requirement.
- Separate local development Compose from production deployment configuration.
- Before changing Docker configuration, inspect current Docker setup and report port conflicts, volume implications, and any destructive operations.
