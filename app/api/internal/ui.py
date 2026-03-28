from __future__ import annotations

from html import escape

from fastapi import APIRouter, Depends, Query
from fastapi.responses import HTMLResponse

from app.api.internal.ui_render import (
    action_chips,
    badge,
    detail_row,
    empty_state,
    join_html,
    metric_card,
    panel,
    render_page,
)
from app.channels.content import ivr_scripts_by_language, whatsapp_templates_by_language
from app.core.dependencies import get_audit_service, get_content_repository, get_delivery_service
from app.models.domain import LanguageCode, SourceType
from app.services.audit import AuditService
from app.services.delivery import DeliveryService

router = APIRouter(tags=["internal-ui"])


@router.get("/ui", response_class=HTMLResponse)
def internal_dashboard(
    audit_service: AuditService = Depends(get_audit_service),
    delivery_service: DeliveryService = Depends(get_delivery_service),
    content_repository=Depends(get_content_repository),
) -> HTMLResponse:
    audits = audit_service.list_recent_guru_answers()
    flagged = audit_service.list_recent_guru_answers(flagged_only=True)
    failures = delivery_service.list_failures()
    sources = content_repository.list_approved()
    whatsapp_templates = whatsapp_templates_by_language()
    ivr_scripts = ivr_scripts_by_language()

    summary = f"""
    <section class="hero">
      <div class="hero-copy">
        <div>
          <p class="eyebrow">Overview</p>
          <h2>Ops Dashboard</h2>
          <p>Internal admin basics are now available inside FastAPI so moderation, failure review, and channel copy review all live against the same in-memory services and API contracts.</p>
        </div>
        <div class="hero-note">
          <h3>Coverage</h3>
          <p class="small">WhatsApp templates: {sum(len(items) for items in whatsapp_templates.values())}</p>
          <p class="small">IVR prompts: {sum(len(items) for items in ivr_scripts.values())}</p>
          <p class="small">Approved content sources: {len(sources)}</p>
        </div>
      </div>
    </section>
    <section class="grid">
      {metric_card(title="Guru Review Queue", value=str(len(audits)), hint=f"{len(flagged)} currently flagged for extra review", href="/internal/ui/review", tone="warn")}
      {metric_card(title="Reminder Failures", value=str(len(failures)), hint="Retry-safe delivery failures waiting for inspection", href="/internal/ui/failures", tone="danger" if failures else "ok")}
      {metric_card(title="Content Source Registry", value=str(len(sources)), hint="Approved devotional sources visible to the RAG path", href="/internal/ui/content", tone="ok")}
      {metric_card(title="Channel Copy Packs", value=str(sum(len(items) for items in whatsapp_templates.values()) + sum(len(items) for items in ivr_scripts.values())), hint="WhatsApp + IVR scripts available for ops review", href="/internal/ui/channels")}
    </section>
    """

    flagged_preview = _render_audit_cards(flagged[:3], empty_message="No flagged guru answers yet.")
    failure_preview = _render_failure_cards(failures[:3], empty_message="No reminder delivery failures recorded.")
    source_preview = _render_source_cards(sources[:3], empty_message="No approved sources are loaded.")

    content = summary + f"""
    <section class="panel-grid">
      {panel("Flagged Guru Answers", flagged_preview, "Fast path into moderation and confidence checks.")}
      {panel("Recent Delivery Failures", failure_preview, "Inspect outbound issues before retry or contact review.")}
      {panel("Approved Source Snapshot", source_preview, "The current devotional corpus exposed to retrieval." )}
    </section>
    """
    return HTMLResponse(render_page(title="Internal Ops Dashboard", subtitle="Review queues, failures, content, and channel copy in one place.", active_nav="dashboard", content=content))


@router.get("/ui/review", response_class=HTMLResponse)
def review_queue(
    flagged_only: bool = Query(default=False),
    language: LanguageCode | None = Query(default=None),
    query_type: str | None = Query(default=None),
    audit_service: AuditService = Depends(get_audit_service),
) -> HTMLResponse:
    audits = audit_service.list_recent_guru_answers(flagged_only=flagged_only)
    filtered = [
        audit
        for audit in audits
        if (language is None or audit.language == language) and (query_type is None or audit.query_type == query_type)
    ]

    filters = f"""
    <form class="filters" method="get">
      <label>
        Flagged Only
        <select name="flagged_only">
          <option value="false" {"selected" if not flagged_only else ""}>All answers</option>
          <option value="true" {"selected" if flagged_only else ""}>Flagged only</option>
        </select>
      </label>
      <label>
        Language
        <select name="language">
          <option value="" {"selected" if language is None else ""}>All languages</option>
          <option value="en" {"selected" if language == "en" else ""}>English</option>
          <option value="hi" {"selected" if language == "hi" else ""}>Hindi</option>
          <option value="gu" {"selected" if language == "gu" else ""}>Gujarati</option>
        </select>
      </label>
      <label>
        Query Type
        <select name="query_type">
          <option value="" {"selected" if query_type is None else ""}>All types</option>
          <option value="scripture_grounded" {"selected" if query_type == "scripture_grounded" else ""}>Scripture grounded</option>
          <option value="factual_devotional" {"selected" if query_type == "factual_devotional" else ""}>Factual devotional</option>
          <option value="general_devotional" {"selected" if query_type == "general_devotional" else ""}>General devotional</option>
          <option value="restricted" {"selected" if query_type == "restricted" else ""}>Restricted</option>
        </select>
      </label>
      <button type="submit">Apply Filters</button>
    </form>
    """
    body = filters + _render_audit_cards(filtered, empty_message="No guru answers match the selected filters.")
    content = panel("Guru Review Queue", body, "Filter by flagged state, language, and classification. Safety flags and refusals are surfaced inline.")
    return HTMLResponse(render_page(title="Guru Review Queue", subtitle="Moderation-first view over recent grounded answers.", active_nav="review", content=content))


@router.get("/ui/failures", response_class=HTMLResponse)
def reminder_failures(
    destination: str | None = Query(default=None),
    delivery_service: DeliveryService = Depends(get_delivery_service),
) -> HTMLResponse:
    failures = delivery_service.list_failures()
    filtered = [failure for failure in failures if destination is None or destination.casefold() in failure.destination.casefold()]

    filters = f"""
    <form class="filters" method="get">
      <label>
        Destination Contains
        <input name="destination" value="{escape(destination or '')}" placeholder="+91 or fail-destination">
      </label>
      <button type="submit">Apply Filters</button>
    </form>
    """
    body = filters + _render_failure_cards(filtered, empty_message="No reminder failures match the selected filters.")
    content = panel("Reminder Failure Queue", body, "Failed outbound deliveries remain visible with retry metadata and dedupe keys.")
    return HTMLResponse(render_page(title="Reminder Failures", subtitle="Operational view for retry-safe delivery incidents.", active_nav="failures", content=content))


@router.get("/ui/content", response_class=HTMLResponse)
def content_sources(
    language: LanguageCode | None = Query(default=None),
    source_type: SourceType | None = Query(default=None),
    q: str | None = Query(default=None),
    content_repository=Depends(get_content_repository),
) -> HTMLResponse:
    sources = content_repository.list_approved()
    query = (q or "").casefold()
    filtered = [
        source
        for source in sources
        if (language is None or source.language == language)
        and (source_type is None or source.source_type == source_type)
        and (
            not query
            or query in source.title.casefold()
            or query in source.tradition.casefold()
            or query in source.citation_ref.casefold()
            or query in source.content_text.casefold()
        )
    ]

    filters = f"""
    <form class="filters" method="get">
      <label>
        Language
        <select name="language">
          <option value="" {"selected" if language is None else ""}>All languages</option>
          <option value="en" {"selected" if language == "en" else ""}>English</option>
          <option value="hi" {"selected" if language == "hi" else ""}>Hindi</option>
          <option value="gu" {"selected" if language == "gu" else ""}>Gujarati</option>
        </select>
      </label>
      <label>
        Source Type
        <select name="source_type">
          <option value="" {"selected" if source_type is None else ""}>All source types</option>
          <option value="scripture" {"selected" if source_type == "scripture" else ""}>Scripture</option>
          <option value="commentary" {"selected" if source_type == "commentary" else ""}>Commentary</option>
          <option value="faq" {"selected" if source_type == "faq" else ""}>FAQ</option>
          <option value="festival_reference" {"selected" if source_type == "festival_reference" else ""}>Festival reference</option>
        </select>
      </label>
      <label>
        Search
        <input name="q" value="{escape(q or '')}" placeholder="Gita, Ekadashi, Bhakti">
      </label>
      <button type="submit">Apply Filters</button>
    </form>
    """
    note = "<p class='small muted'>This is a read-only management screen in the current in-memory slice. It is intended to support review, filtering, and source verification ahead of persistence-backed CRUD.</p>"
    body = filters + note + _render_source_cards(filtered, empty_message="No content sources match the selected filters.")
    content = panel("Content Source Management", body, "Review the devotional corpus that retrieval is allowed to cite.")
    return HTMLResponse(render_page(title="Content Sources", subtitle="Filter the approved source registry by language, type, and text.", active_nav="content", content=content))


@router.get("/ui/channels", response_class=HTMLResponse)
def channel_library() -> HTMLResponse:
    whatsapp_sections = []
    for language, templates in whatsapp_templates_by_language().items():
        cards = []
        for template in templates:
            cards.append(
                f"""
                <article class="list-card">
                  <h3>{escape(template.title)}</h3>
                  <div class="meta">
                    {badge(language.upper(), "default")}
                    {badge(template.category.replace("_", " ").title(), "warn" if template.category == "fallback" else "ok" if template.category == "reminders" else "default")}
                    {badge(template.template_id, "default")}
                  </div>
                  <p class="body">{escape(template.body)}</p>
                  {f"<p class='small muted'>{escape(template.footer)}</p>" if template.footer else ""}
                  {action_chips([action.label for action in template.quick_actions])}
                  {f"<details><summary>Notes</summary><div class='stack'>{join_html([detail_row('Note', note) for note in template.notes])}</div></details>" if template.notes else ""}
                </article>
                """
            )
        whatsapp_sections.append(panel(f"WhatsApp Templates · {language.upper()}", f"<div class='stack'>{''.join(cards)}</div>"))

    ivr_sections = []
    for language, scripts in ivr_scripts_by_language().items():
        cards = []
        for script in scripts:
            cards.append(
                f"""
                <article class="list-card">
                  <h3>{escape(script.title)}</h3>
                  <div class="meta">
                    {badge(language.upper(), "default")}
                    {badge(script.stage.replace("_", " ").title(), "default")}
                    {badge(script.script_id, "default")}
                  </div>
                  <p class="body">{escape(script.prompt_text)}</p>
                  {action_chips([f"{option.digit} · {option.label}" for option in script.options])}
                  <details>
                    <summary>SSML and call-handling notes</summary>
                    <div class="stack">
                      {detail_row("SSML", script.ssml_text)}
                      {detail_row("Fallback", script.fallback_text or "None")}
                      {detail_row("Handoff", script.handoff_text or "None")}
                      {join_html([detail_row('Note', note) for note in script.notes])}
                    </div>
                  </details>
                </article>
                """
            )
        ivr_sections.append(panel(f"IVR Scripts · {language.upper()}", f"<div class='stack'>{''.join(cards)}</div>"))

    content = f"""
    <section class="hero">
      <div class="hero-copy">
        <div>
          <p class="eyebrow">Channel Assets</p>
          <h2>WhatsApp And Phone Copy Library</h2>
          <p>The channel adapters stay thin. These structured libraries centralize reviewed copy for WhatsApp templates and IVR prompts without moving devotional business logic into the channels.</p>
        </div>
        <div class="hero-note">
          <h3>Language Coverage</h3>
          <p class="small">WhatsApp: English, Hindi, Gujarati</p>
          <p class="small">IVR: English, Hindi</p>
          <p class="small">Reminder opt-in / opt-out and long-answer continuation included.</p>
        </div>
      </div>
    </section>
    <div class="split">
      {''.join(whatsapp_sections)}
      {''.join(ivr_sections)}
    </div>
    """
    return HTMLResponse(render_page(title="Channel Library", subtitle="Operational copy pack for WhatsApp templates and IVR scripts.", active_nav="channels", content=content))


def _render_audit_cards(audits: list, *, empty_message: str) -> str:
    if not audits:
        return empty_state(empty_message)
    cards = []
    for audit in audits:
        badges = [
            badge(audit.language.upper(), "default"),
            badge(audit.query_type.replace("_", " ").title(), "default"),
            badge(f"Confidence {audit.confidence_score:.2f}", "ok" if audit.confidence_score >= 0.8 else "warn"),
        ]
        if audit.refusal_reason is not None:
            badges.append(badge(f"Refusal: {audit.refusal_reason}", "danger"))
        for flag in audit.safety_flags:
            badges.append(badge(flag.replace("_", " "), "warn"))

        citations = ", ".join(citation.citation_ref for citation in audit.citations[:2]) or "None"
        cards.append(
            f"""
            <article class="list-card">
              <h3>{escape(audit.query_text)}</h3>
              <div class="meta">{''.join(badges)}</div>
              <p class="body">{escape(audit.answer_text)}</p>
              <details>
                <summary>Audit metadata</summary>
                <div class="stack">
                  {detail_row("Audit ID", audit.audit_id)}
                  {detail_row("Session", audit.session_id)}
                  {detail_row("Citations", citations)}
                  {detail_row("Created", audit.created_at.isoformat())}
                </div>
              </details>
            </article>
            """
        )
    return f"<div class='stack'>{''.join(cards)}</div>"


def _render_failure_cards(failures: list, *, empty_message: str) -> str:
    if not failures:
        return empty_state(empty_message)
    cards = []
    for failure in failures:
        cards.append(
            f"""
            <article class="list-card">
              <h3>{escape(failure.destination)}</h3>
              <div class="meta">
                {badge(failure.channel_type.title(), "default")}
                {badge(failure.status.title(), "danger")}
                {badge(f"Attempts {failure.attempt_count}", "warn")}
              </div>
              <p class="body">{escape(failure.body)}</p>
              <details>
                <summary>Delivery metadata</summary>
                <div class="stack">
                  {detail_row("Delivery ID", failure.delivery_id)}
                  {detail_row("Dedupe Key", failure.dedupe_key)}
                  {detail_row("Error", failure.last_error or "Unknown")}
                  {detail_row("Next Attempt", failure.next_attempt_at.isoformat() if failure.next_attempt_at else "Not scheduled")}
                </div>
              </details>
            </article>
            """
        )
    return f"<div class='stack'>{''.join(cards)}</div>"


def _render_source_cards(sources: list, *, empty_message: str) -> str:
    if not sources:
        return empty_state(empty_message)
    cards = []
    for source in sources:
        cards.append(
            f"""
            <article class="list-card">
              <h3>{escape(source.title)}</h3>
              <div class="meta">
                {badge(source.language.upper(), "default")}
                {badge(source.source_type.replace("_", " ").title(), "ok")}
                {badge(source.tradition, "default")}
              </div>
              <p class="small muted">{escape(source.citation_ref)}</p>
              <p class="body">{escape(source.content_text)}</p>
              <details>
                <summary>Source metadata</summary>
                <div class="stack">
                  {detail_row("Source ID", source.source_id)}
                  {detail_row("Approval", source.approval_status)}
                  {detail_row("Storage Path", source.storage_path)}
                  {detail_row("Approved By", source.approved_by or "Unknown")}
                </div>
              </details>
            </article>
            """
        )
    return f"<div class='stack'>{''.join(cards)}</div>"
