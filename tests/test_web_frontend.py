import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WEB_DIR = ROOT / "web"


def read_text(relative_path: str) -> str:
    return (WEB_DIR / relative_path).read_text()


def test_web_workspace_declares_required_dependencies() -> None:
    package_json = json.loads((WEB_DIR / "package.json").read_text())

    dependencies = package_json["dependencies"]
    for dependency in (
        "next",
        "react",
        "react-dom",
        "next-intl",
        "@supabase/supabase-js",
        "@tanstack/react-query",
    ):
        assert dependency in dependencies

    assert (WEB_DIR / "tailwind.config.ts").exists()
    assert (WEB_DIR / "middleware.ts").exists()
    assert (WEB_DIR / ".env.example").exists()


def test_web_i18n_messages_cover_supported_locales() -> None:
    for locale in ("en", "hi", "gu"):
        messages = json.loads((WEB_DIR / "messages" / f"{locale}.json").read_text())
        assert {"nav", "landing", "panchang", "guru", "reminders", "auth"} <= set(messages)
        assert len(messages["landing"]["hero"]["headlines"]) == 3
        assert len(messages["landing"]["faq"]["items"]) >= 6


def test_web_api_client_targets_consumer_backend_routes() -> None:
    source = read_text("lib/api.ts")

    for endpoint in (
        "/v1/cities/search",
        "/v1/panchang/today",
        "/v1/web/guru/answer",
        "/v1/profile/upsert",
        "/v1/web/reminders/",
        "/v1/web/reminders/subscribe",
        "/v1/web/reminders/unsubscribe",
    ):
        assert endpoint in source


def test_web_routes_and_components_exist_for_consumer_flows() -> None:
    expected_files = (
        "app/[locale]/page.tsx",
        "app/[locale]/panchang/page.tsx",
        "app/[locale]/guru/page.tsx",
        "app/[locale]/reminders/page.tsx",
        "app/[locale]/auth/login/page.tsx",
        "components/landing/landing-page.tsx",
        "components/panchang/panchang-page.tsx",
        "components/guru/guru-page.tsx",
        "components/reminders/reminders-page.tsx",
        "components/auth/login-form.tsx",
    )

    for relative_path in expected_files:
        assert (WEB_DIR / relative_path).exists()


def test_web_pages_reference_expected_ui_sections() -> None:
    landing_source = read_text("components/landing/landing-page.tsx")
    assert "features.items" in landing_source
    assert "faq.items" in landing_source
    assert "hero.primaryCta" in landing_source
    assert 't("whatsapp.primaryCta")' in landing_source

    panchang_source = read_text("components/panchang/panchang-page.tsx")
    assert "CityAutocomplete" in panchang_source
    assert "PanchangCard" in panchang_source

    guru_source = read_text("components/guru/guru-page.tsx")
    assert "AuthGate" in guru_source
    assert "MessageBubble" in guru_source
    assert 't("sources")' in guru_source

    reminders_source = read_text("components/reminders/reminders-page.tsx")
    assert "getReminderSubscription" in reminders_source
    assert "subscribeReminder" in reminders_source
    assert "unsubscribeReminder" in reminders_source


def test_web_manifest_sitemap_and_og_assets_exist() -> None:
    manifest = json.loads((WEB_DIR / "public" / "manifest.webmanifest").read_text())
    assert manifest["name"] == "Devotional Assistant"
    assert manifest["start_url"] == "/hi"
    assert len(manifest["icons"]) == 2

    sitemap_source = read_text("app/sitemap.ts")
    assert "MetadataRoute.Sitemap" in sitemap_source
    assert "/guru" in sitemap_source
    assert "/reminders" in sitemap_source

    for asset in (
        "public/og/home.svg",
        "public/og/panchang.svg",
        "public/og/guru.svg",
        "public/og/reminders.svg",
        "public/icons/icon-192.svg",
        "public/icons/icon-512.svg",
    ):
        assert (WEB_DIR / asset).exists()
