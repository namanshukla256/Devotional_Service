# Backend Implementation Plan

## Backend Goals

- One shared application brain for WhatsApp, phone, and web
- Deterministic orchestration around models
- Fast panchang lookups
- Clear profile and reminder ownership
- Strong auditability for AI guru answers
- Near-zero hosting cost for MVP testing

## Architecture: Modular Monolith

Single FastAPI application with clean package boundaries. Keeps things simple for a solo/small-team MVP — no microservices overhead.

### Why monolith for v1

- Single deployment target — no service discovery, no distributed tracing
- Module boundaries use typed Pydantic interfaces — natural extraction seams if needed later
- One process to run locally, one to deploy

## Application Module Layout

### `app/` — Single FastAPI application entry point

### `app/channels/` — Channel adapters (thin; no business logic)

- `whatsapp.py` — webhook handler, inbound event normalization, outbound formatting
- `connect_voice.py` — Connect Lambda hook, Lex intent extraction, SSML response

### `app/api/v1/` — Public HTTP routes

- `profile.py` — profile upsert and retrieval
- `panchang.py` — panchang query
- `guru.py` — guru answer
- `reminders.py` — subscribe/unsubscribe

### `app/api/internal/` — Ops and admin routes

- `review.py` — low-confidence answer review
- `admin.py` — user/session inspection, content management

### `app/services/` — Business logic (core domain)

- `orchestrator.py` — route to right service, session state, answer policies, channel formatting
- `panchang.py` — city resolution, provider call, cache, localization
- `guru.py` — query classification, retrieval, prompt construction, citation/refusal, logging
- `reminders.py` — subscription CRUD, scheduling, daily message rendering, retries
- `profile.py` — profile CRUD, language/city preferences
- `localization.py` — response templates, glossary, transliteration (Hindi, English, Gujarati)

### `app/repositories/` — Data access (Supabase client)

- `user.py`, `city.py`, `session.py`, `guru_audit.py`, `reminder.py`, `content.py`, `panchang_cache.py`

### `app/providers/` — External service adapters

- `panchang_provider.py` — abstract interface + hosted provider implementation
- `llm.py` — LLM calls via OpenRouter/HuggingFace (LangChain or raw SDK)
- `retrieval.py` — vector search against Supabase pgvector
- `whatsapp_messaging.py` — outbound via AWS End User Messaging Social

### `app/models/` — Pydantic models

- `events.py` — normalized channel events
- `requests.py`, `responses.py` — API models
- `domain.py` — domain entities

### `app/workers/` — Background job handlers

- `reminder_dispatch.py` — reminder sends (cron or queue-triggered)
- `content_indexer.py` — content ingestion and embedding

## Persistence

### Supabase (Postgres + pgvector)

- user profiles
- city metadata
- reminder subscriptions
- session summaries
- conversation messages
- audit records
- content source registry
- vector embeddings for retrieval

### Supabase Storage

- source corpus documents
- prompt assets
- transcript exports

### In-memory or Supabase cache

- panchang daily cache (per city)
- short-lived session context

## Queue And Async Work

- Start simple: background tasks via FastAPI `BackgroundTasks` or a lightweight job runner (e.g., `apscheduler`, `rq`)
- Upgrade to SQS/EventBridge only when scale requires it
- Dead-letter handling via retry tables in Supabase

## CORS And Web Integration

- Enable CORS in FastAPI for the web frontend origin (Vercel domain + localhost in dev)
- Web frontend authenticates via Supabase Auth (JWT tokens) — same auth system used for all channels
- `channel_type = "web"` added as a valid value alongside `whatsapp` and `phone`
- All `/v1/*` routes accept JWT bearer tokens from Supabase Auth client

## Engineering Principles

- Keep models behind service interfaces
- Avoid channel-specific business logic in webhook handlers
- Prefer explicit workflow states over hidden prompt memory
- Log decision metadata for every AI answer
- Require structured Pydantic models between all layers
- Repository pattern for all Supabase access

## Backend Tasks

### Foundation

- [ ] Scaffold FastAPI modular monolith with the package structure above
- [ ] Add config management for env-specific settings
- [ ] Set up Supabase project (Postgres, pgvector, Auth, Storage)
- [ ] Add database migrations
- [ ] Create provider interfaces for panchang and LLM
- [ ] Configure CORS for web frontend origin

### Core features

- [ ] Build profile capture and retrieval flows
- [ ] Build panchang service with provider abstraction and caching
- [ ] Build guru service with LangChain retrieval pipeline
- [ ] Build reminder CRUD and scheduler integration
- [ ] Build localization and response formatting layer (Hindi, English, Gujarati)

### Reliability

- [ ] Add idempotency for inbound webhook processing
- [ ] Add retry-safe outbound delivery handlers
- [ ] Add audit logging for guru answers
- [ ] Add fallback paths for provider or model failures

### Internal tooling

- [ ] Add review endpoints for low-confidence answers
- [ ] Add content source approval endpoints
- [ ] Add delivery failure inspection endpoints

## Acceptance Criteria

- Same question on WhatsApp, phone, and web reaches the same backend intent logic
- Panchang queries return in under 2 seconds from cache
- Guru answers cannot be returned without citations or explicit refusal
- Reminder send jobs are safe to retry
- Total hosting cost stays near zero for MVP testing
