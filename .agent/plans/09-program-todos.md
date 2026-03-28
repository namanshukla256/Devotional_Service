# Program Todo Tracker

## Product

- [x] Finalize v1 scope boundaries
- [x] Finalize languages and city coverage (Hindi, English, Gujarati)
- [x] Finalize devotional tone and persona examples
- [x] Finalize reminder format and timing

## Features

- [x] Design panchang output format
- [x] Design guru answer format with citations
- [x] Design quick actions for WhatsApp
- [x] Design phone menu and fallback tree
- [x] Design web panchang card layout and shareable URL format
- [x] Design web guru chat UI with citation cards

## Backend

- [x] Scaffold FastAPI modular monolith with package structure (see plan 02)
- [x] Add config management for env-specific settings
- [ ] Set up Supabase project (Postgres, pgvector, Auth, Storage)
- [x] Add database migrations
- [x] Create provider interfaces for panchang and LLM
- [x] Add ContentSource, PanchangCache, and ConversationMessage to DB schema
- [x] Implement profile service
- [x] Implement panchang service with provider abstraction and caching
- [x] Implement guru service with LangChain retrieval pipeline
- [x] Implement reminder service with scheduler
- [x] Implement localization layer (Hindi, English, Gujarati)
- [x] Implement audit logging
- [x] Add idempotency for webhook processing
- [x] Add retry-safe outbound delivery handlers
- [x] Configure CORS for web frontend origin
- [x] Add `web` channel_type support across all relevant models and routes
- [x] Add public panchang endpoint (no auth) and city search endpoint

## Frontend And Channels

- [x] Write WhatsApp templates (Hindi, English, Gujarati)
- [x] Write IVR scripts (Hindi, English)
- [x] Build internal admin UI
- [x] Add review queue screens
- [x] Add content source management screens

## Consumer Web App

- [x] Scaffold Next.js project with Tailwind CSS and next-intl
- [x] Add Supabase JS client and phone OTP auth flow
- [x] Build landing page (hero, features, how it works, demo strip, WhatsApp CTA, FAQ, footer)
- [x] Build panchang page with city autocomplete and daily card
- [x] Build guru chat page with citation display
- [x] Build reminder management page
- [x] Add i18n string files for Hindi, English, Gujarati
- [ ] Configure Vercel project and environment variables
- [x] Add OG meta tags and sitemap for SEO
- [x] Add PWA manifest for mobile install
- [ ] Run Lighthouse audit and hit mobile score ≥ 85

## AWS And Infra

- [ ] Claim AWS free credits
- [ ] Set up Supabase project and configure tables
- [ ] Choose deployment target (Railway / Fly.io / EC2)
- [ ] Provision Connect instance and phone number
- [ ] Start WhatsApp Business setup and Meta verification
- [ ] Set up Lex V2 intents for Hindi and English voice
- [ ] Create GitHub Actions CI/CD pipeline
- [ ] Configure secrets (Supabase keys, OpenRouter key, AWS creds)
- [ ] Set up Vercel project for web frontend with environment variables

## Knowledge And Safety

- [ ] Select approved devotional corpus
- [ ] Build content registry in Supabase
- [ ] Write refusal templates (Hindi, English, Gujarati)
- [ ] Create glossary and transliteration rules
- [ ] Create human review workflow
- [ ] Set up OpenRouter or HuggingFace API access for free models
- [ ] Choose and test multilingual embedding model
- [ ] Build RAG pipeline (chunking, embedding, pgvector, similarity search)
- [ ] Implement prompt-based guardrails and post-processing safety

## QA And Launch

- [ ] Build golden test sets
- [ ] Run internal alpha
- [ ] Run small external beta
- [ ] Finish runbooks
- [ ] Approve launch checklist
- [ ] Run Lighthouse audit on web frontend
- [ ] Test web on mobile devices (Android primary)

## Nice-To-Have Later

- [ ] Bhajan phase-2 architecture
- [ ] Voice-note support on WhatsApp
- [ ] Linked identity across channels
- [ ] Temple or community operations extension
- [ ] Event-triggered reminders (beyond daily)
- [ ] Additional regional languages
- [ ] Upgrade to paid LLM models when revenue supports it
- [ ] Migrate to Aurora/ECS if scale requires it
- [ ] Web: shareable panchang cards (image generation)
- [ ] Web: Bhajan audio player page
