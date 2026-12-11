# KUTTABA — PRODUCT REQUIREMENTS DOCUMENT (MULTI-PLATFORM)

**Version:** 2.0  
**Status:** Revised Product Baseline  
**Platforms:** Responsive Web Application + Mobile Application  
**Web:** Next.js + TypeScript  
**Mobile:** Flutter + Dart (Android-first)  
**Backend:** FastAPI + PostgreSQL  
**Development assistant:** Continue for VS Code  
**Content reference:** Kemenag RI, subject to source, accuracy, and licensing validation

## 1. Executive Summary

Kuttaba is a multi-platform Muslim application focused on Quran reading, Quran memorization (Tahfidz), and daily Muslim worship. Users access the same service through a responsive website and a dedicated mobile application.

The core differentiator is structured memorization at ayah level: Ziyadah (new memorization), Tikrar (repetition), and Muraja'ah (review). Both clients use one shared FastAPI backend and PostgreSQL database. A registered user's bookmarks, reading position, memorization progress, plans, targets, review schedule, and activity history synchronize across devices.

Product vision: make Quran memorization and daily worship easier to build into a consistent routine, with continuity between desktop, browser, and mobile.

## 2. Product Goals and KPIs

Goals:
- Deliver a reliable Quran reader on web and mobile.
- Help users create and maintain a Tahfidz routine.
- Track progress at surah and ayah level.
- Make Ziyadah, Tikrar, and Muraja'ah actionable.
- Synchronize user progress across devices.
- Provide daily worship tools without distracting from Tahfidz.

Suggested KPIs: activation, weekly active users, retention, Tahfidz sessions per active user, Muraja'ah completion rate, cross-device sync success rate, sync conflict/error rate, reader performance, crash-free sessions, and responsive/accessibility defects. Set numeric targets after baseline measurement.

## 3. Target Users and Account States

Primary users: beginner Quran memorizers, existing memorizers who need structured Muraja'ah, Quran readers, and users who prefer a larger screen to manage their study plan.

Account states:
- Guest: permitted local features without registration; data initially remains on that device/browser profile.
- Registered: same account on web and mobile, with supported data synchronized.
- Future teacher/student roles are out of MVP scope.

Guest upgrade must offer a clear migration/merge flow for local progress. Explain what will be merged or retained and prevent duplicate records.

## 4. Platform Scope

WEB — Next.js + TypeScript:
The website is a functional application, not only a marketing landing page. It supports registration/login, Quran reader, surah/ayah navigation, translation, search, bookmarks, last-read position, Tahfidz dashboard, plans, targets, Ziyadah, Tikrar, Muraja'ah queue and history, audio where licensed, adhkar, duas, tasbih, daily amal, profile, and sync status.

Web UX: responsive desktop/tablet/mobile-browser layouts; keyboard navigation and visible focus; semantic accessible controls; browser audio and permission handling; loading, empty, offline, and error states; protected routes; secure browser session/token handling. Optional PWA features may be incremental. Full native-mobile offline parity is not promised for web MVP.

MOBILE — Flutter + Dart:
Android-first, architecture ready for future iOS. Supports core Quran and Tahfidz workflows, local database/cache, offline progress capture, queued synchronization, local notifications, audio playback, secure token storage, and guest upgrade.

SHARED:
One identity, common Quran identifiers, shared business rules, progress model, review scheduling rules, and API contract. Platform-specific implementations are allowed for notifications, secure storage, offline cache, background audio, browser permissions, and navigation.

## 5. MVP Functional Requirements

Authentication: guest, register, login, logout, secure session/token lifecycle, account recovery, guest upgrade, shared account, data isolation, account export/deletion policy.

Quran Reader: surah/ayah browsing; Arabic text with correct shaping; Indonesian translation with verified provenance; navigation by supported metadata; search; bookmarks; last-read position; licensed audio; mobile content cache/download where permitted; text-size preferences.

Tahfidz Dashboard: memorization overview; plans and ayah ranges; daily/weekly targets; memorized/in-progress/review-needed states; session history; cross-platform progress.

Ziyadah: start session for selected ayah range; show/hide text for recall; repeat; self-assessment; save verse-level progress; resume interrupted session where possible.

Tikrar: repeat selected ayah/range; configurable count or repeat-until-stopped; clear controls; save activity where appropriate; verified audio mapping/licensing.

Muraja'ah: due-review queue; review selected ranges; self-assessment; review history; next review date; documented initial rule-based scheduler. Adaptive scheduling is P1. Scheduling rules must be consistent across clients.

Daily Muslim: configurable prayer times; adhkar; duas; digital tasbih; daily amal tracker; mobile reminders; browser notifications only with explicit permission.

Synchronization: bookmarks, last-read, plans, targets, ayah-level progress, session history, and Muraja'ah schedule sync for registered users. Show sync status and last successful sync. Mobile queues supported writes offline and retries safely. Use idempotency keys. Define per-entity conflict rules. Never silently replace newer progress with stale state. Guest data remains local until explicit upgrade/sign-in/merge.

## 6. Release Priorities

MVP / P0:
1. Repository, architecture, design system, API foundations.
2. Authentication and guest mode across web and mobile.
3. Shared Quran content model and reader.
4. Bookmarks and last-read synchronization.
5. Tahfidz dashboard, plans, targets, ayah-level progress.
6. Ziyadah and Tikrar.
7. Muraja'ah queue, self-assessment, basic scheduling.
8. Daily Muslim essentials.
9. Mobile offline cache and queued sync for supported data.
10. Responsive web QA, mobile QA, security, release preparation.

P1: Sambung Ayat quiz; adaptive Muraja'ah; private voice recording; analytics; Qibla; Islamic calendar; zakat calculator; curated articles/hadith with source metadata; enhanced PWA/offline web capabilities.

P2: teacher/student; online tasmi'; community/study groups; subscription/premium.

## 7. Technical Architecture

Web: Next.js + TypeScript. Mobile: Flutter + Dart. Backend: FastAPI modular monolith. Database: PostgreSQL. ORM/migrations: SQLAlchemy + Alembic. API: versioned REST (e.g. /api/v1). Mobile local persistence: Drift/SQLite. Web cache/pending actions: IndexedDB or equivalent. Local development: Docker Compose.

High-level:
Users -> Responsive Next.js Web / Flutter Mobile -> HTTPS REST API -> FastAPI modules -> PostgreSQL.

Backend modules: identity/authentication; profile/preferences; Quran catalog/content metadata; bookmarks/reading state; Tahfidz plans/targets; ayah-level progress; Ziyadah/Tikrar sessions; Muraja'ah scheduling/reviews; daily activities; device/sync metadata; content provenance/versioning.

Maintain OpenAPI docs, consistent error responses, pagination, backend authorization, schema validation, and contract tests.


## 7.6 Docker-First Local Development Setup

Docker Compose is the standard local environment for the web application, FastAPI backend, PostgreSQL database, and optional supporting services. Developers should be able to start the core local stack with one command.

### Required local services
- `web`: Next.js development server.
- `api`: FastAPI development server.
- `db`: PostgreSQL with a persistent named volume and health check.

### Optional services
- `adminer` or another database UI, enabled only through an optional Compose profile.
- Redis, only if a concrete feature requires it; do not add infrastructure without a requirement.
- A dedicated worker, only when background jobs are introduced.

### Mobile development
Flutter Android development remains a first-class part of the project, but the Android emulator normally runs on the host machine or a physical device. The Flutter app connects to the Docker-hosted API using the correct host address:
- Android emulator: use the emulator host gateway (commonly `10.0.2.2`) for services exposed on the host.
- Physical Android device: use the development machine's LAN IP and ensure both devices share a reachable network.
- Flutter web/browser: use the exposed local API URL and configure CORS explicitly.

Do not assume `localhost` inside an Android emulator or physical device points to the developer's Mac/PC.

### Docker requirements
- Provide a root `docker-compose.yml`.
- Provide Dockerfiles for web and API development/runtime as appropriate.
- Provide `.env.example` with placeholders only; never commit real secrets.
- Use named volumes for PostgreSQL data.
- Add PostgreSQL health checks and API startup dependency checks.
- Keep database migrations explicit and repeatable.
- Expose configurable host ports; avoid hard-coded port assumptions where practical.
- Add `.dockerignore` files for web and API.
- Document build, start, stop, logs, shell access, migration, seed, and reset commands.
- Keep production deployment configuration separate from local development configuration.
- Never use destructive volume deletion as a routine reset step; explain that it deletes local database data.

### Expected developer commands
```bash
cp .env.example .env
docker compose up --build
docker compose ps
docker compose logs -f api
docker compose down
```

The exact service names and commands must match the actual repository implementation. Document database migration and seed commands after inspecting the project; do not invent command names.

### Local acceptance criteria
- A new developer can configure `.env` from `.env.example`.
- `docker compose up --build` starts web, API, and PostgreSQL.
- PostgreSQL reports healthy before API readiness checks pass.
- Web can call the API using the documented local URL.
- API can connect to PostgreSQL using the Compose service hostname, not `localhost`.
- Data persists across `docker compose down` and subsequent `up` because of a named volume.
- Logs and service status can be inspected with documented commands.
- Flutter mobile can reach the API from an Android emulator or physical device using the documented base URL.

## 8. Synchronization and Data Model

For synchronized entities define stable IDs, created_at/updated_at, revisions where useful, device/source metadata, idempotency behavior, and conflict policy.

Initial policies:
- Session history: append-only, deduplicated by client operation ID.
- Bookmarks: latest valid update wins with server timestamp and deterministic tie-break.
- Last-read: latest valid update per user and reading context.
- Memorization status: explicit state transitions and revision checks; avoid blindly downgrading confirmed progress.
- Review schedule: server recalculates next due date from accepted review result.

Initial conceptual entities: User, UserProfile, DeviceSession, QuranSurah, QuranAyah, QuranTranslation, QuranAudioAsset, Bookmark, ReadingPosition, TahfidzPlan, TahfidzTarget, MemorizationProgress, MemorizationSession, RepetitionSession, MurajaahSchedule, MurajaahReview, DailyAmalRecord, UserPreference, SyncOperation/SyncCheckpoint. Validate ERD, indexes, constraints, and deletion behavior during discovery.

## 9. Content Integrity and Licensing

Validate Quran Arabic text against a trusted source and record source/version. Validate Kemenag translation provenance and licensing/usage terms before distribution. Never invent, paraphrase as Quran text, or alter verse text. Preserve surah/ayah identifiers across platforms. Verify audio source, license, attribution, and ayah mapping. Hadith must include source and authenticity metadata. Provide content versioning and a correction process. Keep Quran text/translation separate from UI strings and user notes.

## 10. UX and Visual Direction

Brand palette: Emerald #102D29, Dark Green #253A35, Gold #C5A66A, Ivory #F6F3EA. Latin font: Plus Jakarta Sans. Arabic font: Noto Naskh Arabic.

Experience: calm, focused, uncluttered, respectful. Prioritize reading and memorization actions. Clearly distinguish Ziyadah, Tikrar, and Muraja'ah. Use responsive web navigation and one-handed mobile patterns. Ensure Arabic line-height and text scaling. Provide loading, empty, error, offline, and sync states. Avoid decoration that reduces Quran readability.

## 11. Security, Privacy, and Reliability

Use HTTPS; modern password hashing; secure access/refresh lifecycle and revocation; backend authorization and user data isolation; rate limits; input validation; safe errors; no secrets in Git; secure mobile storage; browser session/token handling that mitigates XSS/CSRF; private voice recordings if introduced; account export/deletion; minimal personal data; explicit location/microphone/notification permission; backups and migration/rollback strategy.

## 12. Non-Functional Requirements

Responsive layouts across supported browsers; measure API p95 latency and set targets after baseline; graceful intermittent-network behavior; idempotent sync and recoverable retries; accessible keyboard/screen-reader web behavior; stable Arabic rendering; structured logs, error tracking, health checks; automated tests for critical business and sync rules; documented deployment, backup, and recovery.

## 13. Acceptance Criteria and Testing

- Registered user can sign in on web and mobile with same account.
- Bookmark and last-read state created on one platform appear on the other after sync.
- Tahfidz plan and ayah-level progress remain consistent.
- Muraja'ah review updates shared history and next due date.
- Offline mobile actions queue and sync safely when online.
- Retries do not create duplicate session records.
- Guest upgrade preserves eligible local progress.
- Web is usable at desktop, tablet, and mobile-browser widths.
- Another account cannot access private user data.
- Quran content source/version and translation provenance are traceable.

Testing: unit tests for business rules/scheduling/progress transitions; backend integration and authorization tests; API contract tests; web responsive/accessibility/auth tests; mobile persistence/offline/notification/audio tests; cross-platform E2E sync; security tests.

## 14. Delivery Roadmap

Phase 0 — Discovery: audit repo; architecture, ERD, API, design system, content plan, security plan, sync/conflict rules, backlog and risk register.

Phase 1 — Foundation: FastAPI, PostgreSQL/migrations, Next.js web, Flutter mobile, shared API conventions/design tokens, Docker, CI.

Phase 2 — Identity and Quran: guest/auth, guest upgrade, verified Quran content, web/mobile reader, bookmarks and last-read.

Phase 3 — Tahfidz: dashboard, plan, target, ayah progress, Ziyadah, Tikrar.

Phase 4 — Muraja'ah and Daily Muslim: queue/scheduling/history, adhkar, duas, tasbih, daily amal, prayer times.

Phase 5 — Sync and QA: offline mobile queue, idempotent sync, conflict handling, E2E, accessibility, security, release.

## 15. Risks and Open Decisions

1. Quran/translation licensing: confirm distribution terms before bundling.
2. Audio licensing and mapping: verify source, attribution, and ayah alignment.
3. Sync conflicts: test concurrent updates and offline retries.
4. Browser recording: validate permission/device support before voice recording scope.
5. Web offline: full native-mobile offline parity is not assumed for MVP.
6. Prayer times: choose calculation method and configurable location strategy.
7. Hosting/deployment: decide hosting, domain, storage, backup, monitoring, and budget.
8. Platform support: confirm minimum Android and browser matrix during discovery.

## 16. Definition of Done

A task is Done only when acceptance criteria are met, relevant tests pass, manual verification is recorded where needed, security/authorization impact is reviewed, API/docs are updated, web/mobile impact is assessed, TASKS.md is updated with evidence, and unrelated working functionality remains intact.

## 17. Continue Workflow

Continue in VS Code is the coding assistant for this project. At every session: read PRD and TASKS; inspect repository, Git status, branch, commits, code, tests, migrations, and configuration; verify actual implementation; work one logical task at a time; explain scope/files before large changes; run relevant tests; update documentation/backlog; never restart or overwrite the project blindly.

First action: audit repository and create docs/PROJECT_HANDOVER.md. Reconcile TASKS.md against verified code and stop before broad feature implementation until the audit is reviewed.

