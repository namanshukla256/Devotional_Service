# Devotional Assistant

This repository now contains the first backend implementation slice plus the planning pack for an India-first devotional assistant delivered through WhatsApp, phone, and web.

## Current Implementation

- FastAPI backend scaffold in `app/`
- Local config and dependency wiring
- Public city search endpoint
- Public panchang endpoint with provider abstraction and in-memory cache
- Profile upsert and fetch endpoints
- Guru answer endpoint with grounded citations, refusals, and audit logging
- Reminder subscribe and dispatch services with retry-safe delivery dedupe
- Internal review and reminder-failure endpoints
- Internal ops UI for review, reminder failures, content sources, and channel copy
- Idempotent WhatsApp webhook adapter
- Structured WhatsApp and IVR copy libraries for channel operations
- Consumer `web/` workspace with Next.js, Tailwind, `next-intl`, phone OTP auth UI, and localized landing/panchang/guru/reminder pages
- SQL migrations for the planned Postgres schema in `migrations/`
- Automated API tests in `tests/test_api.py`
- Frontend scaffold validation tests in `tests/test_web_frontend.py`

The current backend uses in-memory repositories and a deterministic local panchang provider so development can proceed without Supabase or external provider credentials. The next implementation step is replacing those repositories with real persistence.

The consumer web app scaffold also assumes a real Supabase project and a real Vercel deployment later. This repo now includes the `web/` workspace, but provisioning those external services is still manual.

## Quick Start

1. Create the local environment: `python3 -m venv .venv`
2. Install dependencies: `.venv/bin/pip install -e '.[dev]'`
3. Run the API: `.venv/bin/uvicorn app.main:app --reload`
4. Run tests: `.venv/bin/pytest`

### Web App

1. `cd web`
2. `npm install`
3. `cp .env.example .env.local`
4. Set `NEXT_PUBLIC_API_URL`, `NEXT_PUBLIC_SUPABASE_URL`, and `NEXT_PUBLIC_SUPABASE_ANON_KEY`
5. `npm run dev`

### Available Endpoints

- `GET /health`
- `GET /v1/cities/search?q=ahm`
- `GET /v1/panchang/today?city_id=mumbai&lang=hi`
- `POST /v1/profile/upsert`
- `GET /v1/profile/{user_id}`
- `POST /v1/guru/answer`
- `POST /v1/web/guru/answer`
- `POST /v1/reminders/subscribe`
- `POST /v1/reminders/unsubscribe`
- `GET /v1/reminders/{user_id}?channel_type=whatsapp`
- `GET /v1/web/reminders/{user_id}?channel_type=whatsapp`
- `POST /v1/web/reminders/subscribe`
- `POST /v1/web/reminders/unsubscribe`
- `GET /internal/review/guru-answers`
- `GET /internal/reminders/failures`
- `GET /internal/ui`
- `GET /internal/ui/review`
- `GET /internal/ui/failures`
- `GET /internal/ui/content`
- `GET /internal/ui/channels`
- `POST /channel/whatsapp/inbound`

## Product Direction

- Positioning: devotional information plus AI guru, not a generic assistant
- Launch channels: WhatsApp and phone
- Channel architecture: hybrid AWS
- WhatsApp: primary launch surface for rich usage and multilingual text
- Phone: structured voice self-service through Amazon Connect
- Guardrails: scripture-grounded, conservative, citation-first

## V1 Scope

- Know today's panchang for a city
- Ask about festivals, vrat, tithi, nakshatra, and devotional basics
- Talk to AI guru with grounded answers
- Subscribe to daily devotional reminders
- Support Hindi, English, and Gujarati
- Gujarati on WhatsApp text only in v1; voice (phone) supports Hindi and English

## Out Of Scope For V1

- Personalized astrology, kundli, and muhurta consultation
- Bhajan catalog or streaming as a primary feature
- Donations, bookings, temple commerce, or live pundit escalation
- Open-ended therapy or life advice

## Plan Structure

- `.agent/plans/00-index.md`: master execution overview
- `.agent/plans/01-features-and-user-journeys.md`: product behavior, entry points, and flows
- `.agent/plans/02-backend-implementation.md`: service decomposition, queues, storage, and backend tasks
- `.agent/plans/03-frontend-and-channel-experience.md`: user experience across WhatsApp, phone, and admin tools
- `.agent/plans/04-aws-infrastructure.md`: AWS architecture, networking, IAM, deployment, and channel setup
- `.agent/plans/05-ai-guru-knowledge-and-guardrails.md`: retrieval, content curation, prompting, and refusal policy
- `.agent/plans/06-data-model-and-api-contracts.md`: entities, internal APIs, and event contracts
- `.agent/plans/07-operations-security-and-observability.md`: runbooks, monitoring, incident handling, and compliance
- `.agent/plans/08-testing-rollout-and-launch.md`: QA plan, acceptance criteria, rollout phases, and launch checklist
- `.agent/plans/09-program-todos.md`: consolidated delivery tracker
- `.agent/plans/11-implementation-sequence.md`: active execution checklist
- `.agent/plans/13.consumer-web-app-basics.md`: consumer web scaffold execution plan

## Key Decisions

- Minimal cost MVP — Supabase free tier, free LLM models, AWS free credits for channels
- Amazon Connect for phone (free credits), AWS End User Messaging Social for WhatsApp
- Free LLMs via OpenRouter/HuggingFace; LangChain/LangGraph for orchestration
- Keep devotional business logic in a shared Python backend, not inside channel products
- Panchang provider abstraction — start hosted, swap later
- Bhajan delivery is phase 2 to avoid media-rights and ops complexity in v1

## Suggested Reading Order

1. `.agent/plans/00-index.md`
2. `.agent/plans/01-features-and-user-journeys.md`
3. `.agent/plans/02-backend-implementation.md`
4. `.agent/plans/04-aws-infrastructure.md`
5. `.agent/plans/05-ai-guru-knowledge-and-guardrails.md`
6. `.agent/plans/06-data-model-and-api-contracts.md`
7. `.agent/plans/07-operations-security-and-observability.md`
8. `.agent/plans/08-testing-rollout-and-launch.md`
9. `.agent/plans/09-program-todos.md`
