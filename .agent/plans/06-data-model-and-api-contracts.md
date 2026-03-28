# Data Model And API Contracts

## Core Entities

### UserProfile

- `user_id`
- `channel_type` (whatsapp | phone | web)
- `channel_address`
- `display_name`
- `preferred_language`
- `city_id`
- `timezone`
- `tradition_preference`
- `reminder_opt_in`
- `created_at`
- `last_active_at`

### City

- `city_id`
- `name_en`
- `name_local`
- `state`
- `country`
- `latitude`
- `longitude`
- `timezone`
- `is_active`

### Session

- `session_id`
- `user_id`
- `channel_type`
- `start_time`
- `end_time`
- `primary_intent`
- `status`
- `summary`

### GuruAnswerAudit

- `audit_id`
- `session_id`
- `query_text`
- `query_type`
- `language`
- `answer_text`
- `citations_json`
- `confidence_score`
- `safety_flags_json`
- `refusal_reason`
- `created_at`

### ReminderSubscription

- `subscription_id`
- `user_id`
- `channel_type`
- `schedule_type`
- `local_send_time`
- `language`
- `city_id`
- `is_active`
- `last_sent_at`
- `created_at`

### ContentSource

- `source_id`
- `title`
- `language`
- `tradition`
- `source_type` (scripture, commentary, faq, festival_reference)
- `citation_ref` (URL or canonical reference)
- `storage_path` (Supabase Storage path or external URL)
- `approval_status` (pending, approved, rejected, retired)
- `approved_by`
- `approved_at`
- `last_reviewed_at`
- `created_at`

### PanchangCache

- `cache_key` (composite: city_id + date)
- `city_id`
- `date`
- `provider_response_json`
- `tithi`
- `nakshatra`
- `yoga`
- `karana`
- `sunrise`
- `sunset`
- `festivals_json`
- `language_variants_json` (pre-rendered localized summaries)
- `fetched_at`
- `ttl`

Note: For MVP this lives in Supabase Postgres. Can move to Redis/in-memory cache if performance requires it.

### ConversationMessage

- `message_id`
- `session_id`
- `user_id`
- `role` (user, assistant, system)
- `channel_type`
- `content_text`
- `content_type` (text, quick_reply, audio_transcript)
- `intent_classification`
- `metadata_json`
- `created_at`

## Internal APIs

### Channel ingestion

- `POST /channel/whatsapp/inbound`
- `POST /channel/connect/voice-hook`

### Core features

- `POST /v1/profile/upsert`
- `GET /v1/profile/{user_id}`
- `POST /v1/panchang/query`
- `POST /v1/guru/answer`
- `POST /v1/reminders/subscribe`
- `POST /v1/reminders/unsubscribe`

### Web-specific additions

- `GET /v1/panchang/today?city_id={id}&lang={lang}` — public, no auth required for basic panchang
- `GET /v1/cities/search?q={query}` — city autocomplete for web UI
- `POST /v1/web/guru/answer` — web-authenticated guru Q&A (Supabase JWT auth)
- `POST /v1/web/reminders/subscribe` — web reminder signup (email or WhatsApp number)

### Ops

- `GET /internal/review/guru-answers`
- `POST /internal/review/guru-answers/{audit_id}`
- `GET /internal/reminders/failures`
- `GET /internal/users/{user_id}`

### Content management

- `GET /internal/content-sources`
- `POST /internal/content-sources`
- `PATCH /internal/content-sources/{source_id}`

## Event Contracts

### WhatsApp inbound normalized event

- `event_id`
- `channel = whatsapp`
- `user_external_id`
- `message_type`
- `message_text`
- `media_ref`
- `received_at`
- `raw_payload_ref`

### Connect voice event

- `event_id`
- `channel = phone`
- `contact_id`
- `caller_number`
- `language`
- `intent`
- `utterance_text`
- `received_at`

### Web session event

- `event_id`
- `channel = web`
- `supabase_user_id` (null for anonymous)
- `session_token`
- `query_text`
- `language`
- `received_at`

## API Tasks

- [ ] Finalize user identity strategy across channels
- [ ] Decide whether same person can link WhatsApp and phone identities in v1
- [ ] Define exact payloads for reminder create and update
- [ ] Define localization strategy for API responses
- [ ] Add versioning rules for internal contracts
- [ ] Add ContentSource, PanchangCache, and ConversationMessage to DB migration and Pydantic models
- [ ] Add `web` as valid channel_type across all relevant models
- [ ] Define public vs authenticated API split for web (panchang = public, guru = authenticated)
- [ ] Add CORS configuration for web frontend origin

## Acceptance Criteria

- All core flows can be driven through typed request and response models
- Channel adapters can be changed without altering core business contracts
- Audit schema preserves enough detail to review every guru answer later
- Web frontend can consume all required data without backend changes after initial integration
