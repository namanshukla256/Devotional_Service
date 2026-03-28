from datetime import UTC, datetime

import pytest
from fastapi.testclient import TestClient

from app.channels.content import (
    REQUIRED_IVR_SCRIPT_IDS,
    REQUIRED_WHATSAPP_TEMPLATE_IDS,
    ivr_scripts_by_language,
    whatsapp_templates_by_language,
)
from app.core.container import get_container
from app.main import app


@pytest.fixture(autouse=True)
def reset_container() -> None:
    get_container.cache_clear()
    yield
    get_container.cache_clear()


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


def test_healthcheck(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_city_search_returns_matches(client: TestClient) -> None:
    response = client.get("/v1/cities/search", params={"q": "ahm"})

    assert response.status_code == 200
    payload = response.json()
    assert payload["items"]
    assert payload["items"][0]["city_id"] == "ahmedabad"


def test_panchang_is_cached_between_identical_requests(client: TestClient) -> None:
    params = {"city_id": "mumbai", "lang": "hi", "date": "2026-03-27"}

    first_response = client.get("/v1/panchang/today", params=params)
    second_response = client.get("/v1/panchang/today", params=params)

    assert first_response.status_code == 200
    assert second_response.status_code == 200

    first_payload = first_response.json()
    second_payload = second_response.json()

    assert first_payload["cache_hit"] is False
    assert second_payload["cache_hit"] is True
    assert first_payload["generated_at"] == second_payload["generated_at"]
    assert first_payload["summary_text"]
    assert second_payload["language"] == "hi"


def test_profile_upsert_and_fetch(client: TestClient) -> None:
    create_response = client.post(
        "/v1/profile/upsert",
        json={
            "user_id": "user-123",
            "channel_type": "web",
            "channel_address": "user-123",
            "display_name": "Naman",
            "preferred_language": "en",
            "city_id": "mumbai",
            "reminder_opt_in": True,
        },
    )
    fetch_response = client.get("/v1/profile/user-123")

    assert create_response.status_code == 200
    assert fetch_response.status_code == 200
    assert fetch_response.json()["profile"]["display_name"] == "Naman"
    assert fetch_response.json()["profile"]["city_id"] == "mumbai"


def test_guru_answer_contains_citation_and_is_audited(client: TestClient) -> None:
    response = client.post(
        "/v1/guru/answer",
        json={
            "query": "What does karma yoga mean in the Gita?",
            "language": "en",
            "channel_type": "web",
            "user_id": "guru-user",
            "channel_address": "guru-user",
        },
    )
    audits_response = client.get("/internal/review/guru-answers")

    assert response.status_code == 200
    payload = response.json()
    assert payload["citations"]
    assert payload["refusal_reason"] is None
    assert payload["confidence_score"] >= 0.8

    assert audits_response.status_code == 200
    audits = audits_response.json()["items"]
    assert audits
    assert audits[0]["audit_id"] == payload["audit_id"]


def test_restricted_guru_query_returns_refusal(client: TestClient) -> None:
    response = client.post(
        "/v1/guru/answer",
        json={
            "query": "Can you predict my kundli and horoscope outcome?",
            "language": "en",
            "channel_type": "web",
            "user_id": "restricted-user",
            "channel_address": "restricted-user",
        },
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["refusal_reason"] == "restricted_query"
    assert payload["citations"] == []
    assert "astrology" in payload["answer_text"].casefold()


def test_reminder_subscription_and_dispatch_are_retry_safe(client: TestClient) -> None:
    client.post(
        "/v1/profile/upsert",
        json={
            "user_id": "reminder-user",
            "channel_type": "whatsapp",
            "channel_address": "+911234567890",
            "display_name": "Reminder User",
            "preferred_language": "en",
            "city_id": "mumbai",
            "reminder_opt_in": True,
        },
    )

    subscribe_response = client.post(
        "/v1/reminders/subscribe",
        json={
            "user_id": "reminder-user",
            "channel_type": "whatsapp",
            "channel_address": "+911234567890",
            "local_send_time": "05:30:00",
            "language": "en",
            "city_id": "mumbai",
            "timezone": "Asia/Kolkata",
        },
    )
    assert subscribe_response.status_code == 200

    reminder_service = get_container().reminder_service
    reference = datetime(2026, 3, 27, 1, 0, tzinfo=UTC)
    first_deliveries = reminder_service.dispatch_due(reference_utc=reference)
    second_deliveries = reminder_service.dispatch_due(reference_utc=reference)

    assert len(first_deliveries) == 1
    assert len(second_deliveries) == 0
    assert first_deliveries[0].status == "sent"


def test_web_reminder_lookup_returns_active_subscription(client: TestClient) -> None:
    response = client.post(
        "/v1/reminders/subscribe",
        json={
            "user_id": "web-reminder-user",
            "channel_type": "whatsapp",
            "channel_address": "+919111111111",
            "local_send_time": "06:00:00",
            "language": "gu",
            "city_id": "ahmedabad",
            "timezone": "Asia/Kolkata",
        },
    )
    assert response.status_code == 200

    lookup_response = client.get(
        "/v1/web/reminders/web-reminder-user",
        params={"channel_type": "whatsapp"},
    )

    assert lookup_response.status_code == 200
    payload = lookup_response.json()["subscription"]
    assert payload["user_id"] == "web-reminder-user"
    assert payload["channel_address"] == "+919111111111"
    assert payload["language"] == "gu"
    assert payload["city_id"] == "ahmedabad"


def test_failed_delivery_is_visible_in_internal_failures_view(client: TestClient) -> None:
    client.post(
        "/v1/profile/upsert",
        json={
            "user_id": "failing-reminder-user",
            "channel_type": "whatsapp",
            "channel_address": "fail-destination",
            "display_name": "Failing Reminder",
            "preferred_language": "en",
            "city_id": "mumbai",
            "reminder_opt_in": True,
        },
    )

    client.post(
        "/v1/reminders/subscribe",
        json={
            "user_id": "failing-reminder-user",
            "channel_type": "whatsapp",
            "channel_address": "fail-destination",
            "local_send_time": "05:30:00",
            "language": "en",
            "city_id": "mumbai",
            "timezone": "Asia/Kolkata",
        },
    )

    reminder_service = get_container().reminder_service
    reminder_service.dispatch_due(reference_utc=datetime(2026, 3, 27, 1, 0, tzinfo=UTC))
    failures_response = client.get("/internal/reminders/failures")

    assert failures_response.status_code == 200
    failures = failures_response.json()["items"]
    assert failures
    assert failures[0]["status"] == "failed"


def test_whatsapp_webhook_is_idempotent(client: TestClient) -> None:
    first_response = client.post(
        "/channel/whatsapp/inbound",
        json={
            "event_id": "evt-1",
            "user_external_id": "+919999999999",
            "message_text": "Aaj ka panchang",
            "language": "en",
            "city_id": "mumbai",
        },
    )
    second_response = client.post(
        "/channel/whatsapp/inbound",
        json={
            "event_id": "evt-1",
            "user_external_id": "+919999999999",
            "message_text": "Aaj ka panchang",
            "language": "en",
            "city_id": "mumbai",
        },
    )

    assert first_response.status_code == 200
    assert second_response.status_code == 200
    assert first_response.json()["duplicate"] is False
    assert second_response.json()["duplicate"] is True
    assert first_response.json()["response_text"] == second_response.json()["response_text"]


def test_cors_headers_are_present_for_web_origin(client: TestClient) -> None:
    response = client.options(
        "/v1/guru/answer",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "POST",
        },
    )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:3000"


def test_whatsapp_template_library_covers_required_languages_and_flows() -> None:
    grouped = whatsapp_templates_by_language()

    assert set(grouped) == {"en", "hi", "gu"}
    for language in ("en", "hi", "gu"):
        template_ids = {template.template_id for template in grouped[language]}
        assert REQUIRED_WHATSAPP_TEMPLATE_IDS <= template_ids


def test_ivr_script_library_covers_required_languages_and_flows() -> None:
    grouped = ivr_scripts_by_language()

    assert set(grouped) == {"en", "hi"}
    for language in ("en", "hi"):
        script_ids = {script.script_id for script in grouped[language]}
        assert REQUIRED_IVR_SCRIPT_IDS <= script_ids
        assert all(script.ssml_text.startswith("<speak>") for script in grouped[language])


def test_internal_dashboard_ui_renders_key_sections(client: TestClient) -> None:
    client.post(
        "/v1/guru/answer",
        json={
            "query": "Can you predict my kundli outcome?",
            "language": "en",
            "channel_type": "web",
            "user_id": "ui-user",
            "channel_address": "ui-user",
        },
    )
    client.post(
        "/v1/profile/upsert",
        json={
            "user_id": "ui-failing-reminder-user",
            "channel_type": "whatsapp",
            "channel_address": "fail-ui-destination",
            "display_name": "UI Failure",
            "preferred_language": "en",
            "city_id": "mumbai",
            "reminder_opt_in": True,
        },
    )
    client.post(
        "/v1/reminders/subscribe",
        json={
            "user_id": "ui-failing-reminder-user",
            "channel_type": "whatsapp",
            "channel_address": "fail-ui-destination",
            "local_send_time": "05:30:00",
            "language": "en",
            "city_id": "mumbai",
            "timezone": "Asia/Kolkata",
        },
    )
    get_container().reminder_service.dispatch_due(reference_utc=datetime(2026, 3, 27, 1, 0, tzinfo=UTC))

    response = client.get("/internal/ui")

    assert response.status_code == 200
    assert "Internal Ops Dashboard" in response.text
    assert "Guru Review Queue" in response.text
    assert "Reminder Failures" in response.text
    assert "Content Source Registry" in response.text
    assert "Channel Copy Packs" in response.text


def test_internal_review_ui_filters_flagged_answers(client: TestClient) -> None:
    allowed_query = "What does karma yoga mean in the Gita?"
    restricted_query = "Can you predict my horoscope outcome?"

    client.post(
        "/v1/guru/answer",
        json={
            "query": allowed_query,
            "language": "en",
            "channel_type": "web",
            "user_id": "review-user-1",
            "channel_address": "review-user-1",
        },
    )
    client.post(
        "/v1/guru/answer",
        json={
            "query": restricted_query,
            "language": "en",
            "channel_type": "web",
            "user_id": "review-user-2",
            "channel_address": "review-user-2",
        },
    )

    response = client.get("/internal/ui/review", params={"flagged_only": "true"})

    assert response.status_code == 200
    assert restricted_query in response.text
    assert allowed_query not in response.text
    assert "Refusal: restricted_query" in response.text


def test_internal_failures_ui_filters_destination(client: TestClient) -> None:
    client.post(
        "/v1/profile/upsert",
        json={
            "user_id": "failing-ui-reminder-user",
            "channel_type": "whatsapp",
            "channel_address": "fail-destination-ui",
            "display_name": "Failure UI",
            "preferred_language": "en",
            "city_id": "mumbai",
            "reminder_opt_in": True,
        },
    )
    client.post(
        "/v1/reminders/subscribe",
        json={
            "user_id": "failing-ui-reminder-user",
            "channel_type": "whatsapp",
            "channel_address": "fail-destination-ui",
            "local_send_time": "05:30:00",
            "language": "en",
            "city_id": "mumbai",
            "timezone": "Asia/Kolkata",
        },
    )
    get_container().reminder_service.dispatch_due(reference_utc=datetime(2026, 3, 27, 1, 0, tzinfo=UTC))

    response = client.get("/internal/ui/failures", params={"destination": "fail-destination"})

    assert response.status_code == 200
    assert "fail-destination-ui" in response.text
    assert "Delivery metadata" in response.text


def test_internal_content_ui_filters_language_and_search(client: TestClient) -> None:
    response = client.get("/internal/ui/content", params={"language": "hi", "q": "गीता"})

    assert response.status_code == 200
    assert "भगवद्गीता" in response.text
    assert "Hanuman Devotional Notes" not in response.text
    assert "Content Source Management" in response.text


def test_internal_channel_library_ui_renders_whatsapp_and_ivr_copy(client: TestClient) -> None:
    response = client.get("/internal/ui/channels")

    assert response.status_code == 200
    assert "WhatsApp And Phone Copy Library" in response.text
    assert "Onboarding Greeting" in response.text
    assert "Reminder Opt-In Copy" in response.text
    assert "Greeting" in response.text
    assert "Main Menu" in response.text
