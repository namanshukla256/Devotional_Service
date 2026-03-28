# Devotional Assistant Implementation Plan

## Summary

Build a devotional assistant with a strong India reality fit:

- WhatsApp-first for recurring usage and multilingual text
- Phone support for structured devotional self-service
- Consumer web app for discovery, panchang, and AI guru Q&A
- Scripture-grounded AI guru
- Fast panchang responses and daily reminders
- AWS-first architecture with a Python backend

## System Shape

- Channel layer: WhatsApp, phone, and web
- Shared application layer: orchestration, profile management, reminders, panchang, AI guru
- Knowledge layer: curated devotional corpus with retrieval and citations
- Operations layer: monitoring, moderation, auditability, and review queues

## Workstreams

1. Product and feature definition
2. Channel and UX design (WhatsApp, phone, web)
3. Backend service implementation
4. AWS infrastructure and deployment
5. Knowledge and safety systems
6. QA, rollout, and launch readiness
7. Consumer web app and landing page

## Default Assumptions

- Languages: Hindi, English, Gujarati
- Voice (phone): Hindi and English only in v1
- Gujarati: WhatsApp text only in v1
- Persona: warm, respectful, non-dogmatic
- Knowledge posture: answer only from approved sources when the query is spiritual or scriptural
- Web: public panchang (no auth), authenticated guru chat (Supabase Auth / phone OTP)

## Milestones

### Milestone 0: Foundations

- Finalize product scope
- Select initial devotional corpus
- Choose panchang provider strategy
- Start WhatsApp Business verification
- Provision dev AWS accounts and environments

### Milestone 1: Private Alpha

- WhatsApp onboarding and profile capture
- Basic panchang query flow
- First AI guru answer flow with citations
- Reminder subscription and daily message delivery
- Internal admin panel or ops console basics
- Web landing page (static, no interactive features)

### Milestone 2: Channel Expansion

- Amazon Connect phone flow for panchang and guru
- Lex intent routing for Hindi and English
- Contact Lens and transcript review
- Better failure handling and moderation tooling
- Web panchang viewer (interactive, city selection)

### Milestone 3: Beta Readiness

- Human QA on language packs (Hindi, English, Gujarati)
- Golden test set for panchang and guru
- Performance and delivery monitoring
- Production runbooks and incident process
- Web guru chat live, web reminder signup live

## Deliverables

- Production-ready architecture docs
- Implementation checklist per subsystem
- Interface contracts
- Launch and support runbooks

## Resolved Decisions

- [x] **Languages**: Hindi, English, and Gujarati. Gujarati is WhatsApp text only in v1. Voice (phone) supports Hindi and English only.
- [x] **City coverage**: v1 launch starts with Ahmedabad, Bengaluru, Delhi, Hyderabad, Jaipur, Kolkata, Mumbai, and Varanasi.
- [x] **V1 scope boundary**: No personalized astrology, kundli, muhurta, bhajan streaming, live escalation, or web-only reminders in v1.
- [x] **Tone and persona**: Warm, respectful, concise devotional guide; never claims authority or guaranteed outcomes.
- [x] **Panchang provider**: Start with a hosted external provider behind an abstraction layer. Swap to in-house calculation later if needed.
- [x] **Reminders**: Daily devotional reminders only in v1. Event-triggered reminders deferred to phase 2.
- [x] **Reminder timing**: Default `06:30` local time, selectable between `05:30` and `08:30` in 30-minute increments.
- [x] **Admin UI**: Simple internal admin UI included in v1 (see plan 03 for design). Covers review queues, user/session inspection, reminder management.
- [x] **Web frontend**: React (Next.js) + Tailwind CSS, hosted on Vercel free tier. Public panchang, authenticated guru chat, reminder sign-up via phone OTP.
- [x] **Plan location**: All plans consolidated to `.agent/plans/` as the single source of truth.
