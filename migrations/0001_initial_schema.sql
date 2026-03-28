CREATE EXTENSION IF NOT EXISTS pgcrypto;
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS cities (
    city_id TEXT PRIMARY KEY,
    name_en TEXT NOT NULL,
    name_local TEXT NOT NULL,
    state TEXT NOT NULL,
    country TEXT NOT NULL DEFAULT 'India',
    latitude DOUBLE PRECISION NOT NULL,
    longitude DOUBLE PRECISION NOT NULL,
    timezone TEXT NOT NULL DEFAULT 'Asia/Kolkata',
    is_active BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS user_profiles (
    user_id TEXT PRIMARY KEY,
    channel_type TEXT NOT NULL CHECK (channel_type IN ('whatsapp', 'phone', 'web')),
    channel_address TEXT NOT NULL,
    display_name TEXT,
    preferred_language TEXT NOT NULL CHECK (preferred_language IN ('en', 'hi', 'gu')),
    city_id TEXT REFERENCES cities (city_id),
    timezone TEXT NOT NULL DEFAULT 'Asia/Kolkata',
    tradition_preference TEXT,
    reminder_opt_in BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    last_active_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS content_sources (
    source_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    language TEXT NOT NULL CHECK (language IN ('en', 'hi', 'gu')),
    tradition TEXT NOT NULL,
    source_type TEXT NOT NULL CHECK (source_type IN ('scripture', 'commentary', 'faq', 'festival_reference')),
    citation_ref TEXT NOT NULL,
    storage_path TEXT NOT NULL,
    approval_status TEXT NOT NULL CHECK (approval_status IN ('pending', 'approved', 'rejected', 'retired')),
    approved_by TEXT,
    approved_at TIMESTAMPTZ,
    last_reviewed_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    content_text TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS panchang_cache (
    cache_key TEXT PRIMARY KEY,
    city_id TEXT NOT NULL REFERENCES cities (city_id),
    language TEXT NOT NULL CHECK (language IN ('en', 'hi', 'gu')),
    date DATE NOT NULL,
    provider_response_json JSONB NOT NULL,
    tithi TEXT NOT NULL,
    nakshatra TEXT NOT NULL,
    yoga TEXT NOT NULL,
    karana TEXT NOT NULL,
    sunrise TIME NOT NULL,
    sunset TIME NOT NULL,
    festivals_json JSONB NOT NULL DEFAULT '[]'::JSONB,
    localized_summary TEXT NOT NULL,
    provider_name TEXT NOT NULL,
    fetched_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    ttl_seconds INTEGER NOT NULL DEFAULT 21600,
    UNIQUE (city_id, language, date)
);

CREATE TABLE IF NOT EXISTS conversation_messages (
    message_id TEXT PRIMARY KEY,
    session_id TEXT NOT NULL,
    user_id TEXT NOT NULL REFERENCES user_profiles (user_id),
    role TEXT NOT NULL CHECK (role IN ('user', 'assistant', 'system')),
    channel_type TEXT NOT NULL CHECK (channel_type IN ('whatsapp', 'phone', 'web')),
    content_text TEXT NOT NULL,
    content_type TEXT NOT NULL CHECK (content_type IN ('text', 'quick_reply', 'audio_transcript')),
    intent_classification TEXT,
    metadata_json JSONB NOT NULL DEFAULT '{}'::JSONB,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS guru_answer_audits (
    audit_id TEXT PRIMARY KEY,
    session_id TEXT NOT NULL,
    query_text TEXT NOT NULL,
    query_type TEXT NOT NULL CHECK (query_type IN ('factual_devotional', 'scripture_grounded', 'restricted', 'general_devotional')),
    language TEXT NOT NULL CHECK (language IN ('en', 'hi', 'gu')),
    answer_text TEXT NOT NULL,
    citations_json JSONB NOT NULL DEFAULT '[]'::JSONB,
    confidence_score DOUBLE PRECISION NOT NULL,
    safety_flags_json JSONB NOT NULL DEFAULT '[]'::JSONB,
    refusal_reason TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS reminder_subscriptions (
    subscription_id TEXT PRIMARY KEY,
    user_id TEXT NOT NULL REFERENCES user_profiles (user_id),
    channel_type TEXT NOT NULL CHECK (channel_type IN ('whatsapp', 'phone', 'web')),
    channel_address TEXT NOT NULL,
    schedule_type TEXT NOT NULL CHECK (schedule_type IN ('daily')),
    local_send_time TIME NOT NULL,
    language TEXT NOT NULL CHECK (language IN ('en', 'hi', 'gu')),
    city_id TEXT NOT NULL REFERENCES cities (city_id),
    timezone TEXT NOT NULL DEFAULT 'Asia/Kolkata',
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    last_sent_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS idempotency_keys (
    event_id TEXT PRIMARY KEY,
    response_payload JSONB NOT NULL,
    processed_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS outbound_deliveries (
    delivery_id TEXT PRIMARY KEY,
    subscription_id TEXT REFERENCES reminder_subscriptions (subscription_id),
    channel_type TEXT NOT NULL CHECK (channel_type IN ('whatsapp', 'phone', 'web')),
    destination TEXT NOT NULL,
    body TEXT NOT NULL,
    dedupe_key TEXT NOT NULL UNIQUE,
    status TEXT NOT NULL CHECK (status IN ('pending', 'sent', 'failed')),
    attempt_count INTEGER NOT NULL DEFAULT 0,
    last_error TEXT,
    next_attempt_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    sent_at TIMESTAMPTZ
);

CREATE INDEX IF NOT EXISTS idx_content_sources_language_status ON content_sources (language, approval_status);
CREATE INDEX IF NOT EXISTS idx_panchang_cache_lookup ON panchang_cache (city_id, language, date);
CREATE INDEX IF NOT EXISTS idx_conversation_messages_session ON conversation_messages (session_id, created_at);
CREATE INDEX IF NOT EXISTS idx_guru_answer_audits_created ON guru_answer_audits (created_at DESC);
CREATE INDEX IF NOT EXISTS idx_reminder_subscriptions_active ON reminder_subscriptions (is_active, local_send_time);
CREATE INDEX IF NOT EXISTS idx_outbound_deliveries_status ON outbound_deliveries (status, next_attempt_at);
