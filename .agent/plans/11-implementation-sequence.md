# ⚠️ Medium — Execution Sequence

## Goal

Implement the product in vertical slices so progress is shippable and testable at every phase.

## Working Rules

- `PROGRESS.md` stays milestone-level only.
- This file is the step-by-step implementation tracker.
- Each phase is complete only when its validation checks pass.

## Phase 0: Foundations

- [x] Scaffold Python backend package structure
- [x] Add FastAPI app entry point and config wiring
- [x] Add local `venv`-friendly Python project metadata
- [x] Add initial automated API tests

Validation
- [x] `.venv/bin/pytest` passes
- [x] `.venv/bin/uvicorn app.main:app --reload` starts locally

## Phase 1: Core Alpha Slice

- [x] Add city search endpoint
- [x] Add panchang endpoint with provider abstraction
- [x] Add local in-memory cache path for repeated requests
- [x] Add profile upsert and fetch endpoints

Validation
- [x] `/v1/cities/search?q=ahm` returns Ahmedabad
- [x] `/v1/panchang/today?city_id=mumbai&lang=hi` returns localized data
- [x] Repeated panchang request hits cache
- [x] Profile upsert then fetch returns the stored profile

## Phase 2: Persistence Upgrade

- [ ] Replace in-memory repositories with Supabase-backed repositories
- [x] Add database migrations for `UserProfile`, `City`, `PanchangCache`, `ConversationMessage`, `GuruAnswerAudit`, `ReminderSubscription`
- [ ] Seed the city catalog into the database

Validation
- [ ] Migrations apply cleanly on an empty database
- [ ] App runs against Supabase without code changes to route handlers

## Phase 3: Guru Slice

- [x] Add approved-source registry
- [x] Add retrieval pipeline and citation formatting
- [x] Add refusal path when evidence is missing
- [x] Add audit logging per answer

Validation
- [x] Guru answer always includes citation or refusal
- [x] Audit record is written for every answer

## Phase 4: Reminder Slice

- [x] Add reminder subscribe/unsubscribe endpoints
- [x] Add scheduler or job runner abstraction
- [x] Add retry-safe dispatch semantics

Validation
- [ ] Subscription persists and can be toggled
- [x] Dispatch logic is safe to retry

## Phase 5: Channel And Web Integration

- [x] Add WhatsApp channel adapter
- [x] Add web-authenticated guru endpoint
- [x] Add public web panchang integration path
- [ ] Add phone flow only after WhatsApp path is stable

Validation
- [x] Same panchang logic is reached from API and channel entrypoints
- [x] Web can consume backend without contract changes
