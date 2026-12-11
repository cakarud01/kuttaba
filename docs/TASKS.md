# Kuttaba Multi-Platform Backlog

Statuses: TODO / IN_PROGRESS / BLOCKED / DONE. Mark DONE only with verification evidence.

## Phase 0 — Discovery and Architecture
- [x] P0-001 Audit repository, Git status, and implementation. (DONE — see `docs/PROJECT_HANDOVER.md`; dedicated KUTTABA repo created, initial foundation implemented.)
- [x] P0-002 Create `docs/PROJECT_HANDOVER.md`. (DONE — same file.)
- [ ] P0-003 Confirm web, mobile, and backend structure. (PARTIAL — web + backend scaffolded and Docker-verified; Flutter not scaffolded yet.)
- [ ] P0-004 Architecture diagram and deployment outline.
- [ ] P0-005 ERD and data ownership model.
- [ ] P0-006 Versioned REST API/OpenAPI contracts.
- [ ] P0-007 Cross-platform sync and conflict-resolution rules.
- [ ] P0-008 Validate Quran/translation/audio sources and licensing.
- [ ] P0-009 Design system and responsive UX.
- [ ] P0-010 Security and privacy review.
- [x] P0-011 Reconcile backlog with actual repository status. (DONE for the foundation scope — see PROJECT_HANDOVER.md; full project reconciliation pending mobile/Tahfidz code.)

## Phase 1 — Foundation
- [x] P1-001 FastAPI foundation and health checks. (DONE — `/health`, `/health/db`, `/api/v1/ping`; verified via `docker compose`.)
- [ ] P1-002 PostgreSQL, SQLAlchemy, Alembic, migrations. (PARTIAL — PostgreSQL running with named volume + health check + API connectivity verified; Alembic migrations not added yet.)
- [x] P1-003 Next.js + TypeScript web foundation. (DONE — App Router, health-aware home page; verified via `docker compose`, HTTP 200.)
- [ ] P1-004 Flutter Android-first foundation. (TODO — Flutter not scaffolded; runs on host, not in Docker.)
- [x] P1-005 API conventions, errors, OpenAPI. (DONE — FastAPI OpenAPI docs at `/docs`; versioned prefix `/api/v1`; error handling via HTTPException.)
- [x] P1-006 Shared design tokens and UI foundations. (DONE for foundation — brand palette + typography tokens in `web/app/globals.css`; shared design-token package pending.)
- [x] P1-007 Docker Compose local stack for Next.js, FastAPI, and PostgreSQL. (DONE — verified `docker compose up --build`, `down`, `ps`, health checks.)
- [x] P1-009 Dockerfiles, .dockerignore, .env.example, DB health checks, and persistent volume. (DONE — web/backend Dockerfiles, .dockerignore both sides, `.env.example` placeholders, `pg_isready` healthcheck, named volume `kuttaba_postgres_data`.)
- [x] P1-010 Document local Docker commands, migrations/seeds, and Flutter emulator/device API connectivity. (DONE — see `docs/LOCAL_DEVELOPMENT.md`.)
- [ ] P1-008 CI and automated test foundations. (TODO — no CI yet.)

## Phase 2 — Identity and Quran
- [ ] P2-001 Guest mode.
- [ ] P2-002 Registration, login, logout, session lifecycle.
- [ ] P2-003 Guest upgrade and progress migration.
- [ ] P2-004 Verified Quran content ingestion.
- [ ] P2-005 Quran reader web.
- [ ] P2-006 Quran reader mobile.
- [ ] P2-007 Search, navigation, translation, preferences.
- [ ] P2-008 Bookmark and last-read API.
- [ ] P2-009 Cross-platform bookmark/reading sync.

## Phase 3 — Tahfidz Core
- [ ] P3-001 Tahfidz dashboard web/mobile.
- [ ] P3-002 Plans and targets.
- [ ] P3-003 Ayah-level progress model/API.
- [ ] P3-004 Ziyadah session.
- [ ] P3-005 Tikrar session and repeat controls.
- [ ] P3-006 Session history and progress summary.

## Phase 4 — Muraja'ah and Daily Muslim
- [ ] P4-001 Muraja'ah scheduling rules and tests.
- [ ] P4-002 Due-review queue and review session.
- [ ] P4-003 Self-assessment and review history.
- [ ] P4-004 Adhkar and duas with source metadata.
- [ ] P4-005 Digital tasbih.
- [ ] P4-006 Daily amal tracker.
- [ ] P4-007 Prayer-time calculation and settings.
- [ ] P4-008 Mobile notifications and reminders.

## Phase 5 — Synchronization, QA, Release
- [ ] P5-001 Mobile offline cache and pending-operation queue.
- [ ] P5-002 Idempotent sync API and retries.
- [ ] P5-003 Conflict resolution.
- [ ] P5-004 Sync status/recovery UX.
- [ ] P5-005 Cross-platform E2E tests.
- [ ] P5-006 Responsive web and accessibility QA.
- [ ] P5-007 Mobile device QA and performance.
- [ ] P5-008 Security, backup, monitoring, release checklist.

## Phase 6 — P1 Enhancements
- [ ] P6-001 Sambung Ayat quiz.
- [ ] P6-002 Adaptive Muraja'ah.
- [ ] P6-003 Private voice recording.
- [ ] P6-004 Analytics and learning insights.
- [ ] P6-005 Qibla and Islamic calendar.
- [ ] P6-006 Zakat calculator and curated learning content.
- [ ] P6-007 Evaluate PWA/offline web improvements.

## Phase 7 — P2 Expansion
- [ ] P7-001 Teacher/student roles.
- [ ] P7-002 Online tasmi'.
- [ ] P7-003 Community/study groups.
- [ ] P7-004 Subscription/premium.
