# CLAUDE.md

India-first devotional assistant — WhatsApp, phone, and web. Panchang, AI guru Q&A with citations, daily reminders. Hindi, English, Gujarati.

## Stack
- Backend: Python + FastAPI
- Database: Supabase (Postgres, pgvector, Auth, Storage)
- LLM: Free models via OpenRouter or HuggingFace (Llama, Mistral, etc.)
- Orchestration: LangChain / LangGraph where it simplifies things
- Channels: AWS Connect (phone, free credits), AWS End User Messaging Social (WhatsApp)
- Web frontend: Next.js + Tailwind CSS, hosted on Vercel free tier
- Observability: LangSmith (free tier)

## Rules
- Python backend must use a `venv` virtual environment
- Use Pydantic for structured LLM outputs
- Channel adapters (WhatsApp, Connect) must not contain business logic — domain logic lives in shared services
- Every guru answer must include citations or an explicit refusal
- Log decision metadata for every AI answer (classification, confidence, safety flags)
- Idempotency required on inbound webhook handlers
- Reminder jobs must be retry-safe
- Keep costs near zero — use Supabase free tier, free LLM models, AWS free credits

## Planning
- All plans live in `.agent/plans/` — single source of truth (`00-index.md` through `10-web-frontend.md`)
- Naming convention: `{sequence}.{plan-name}.md` (e.g., `1.auth-setup.md`, `2.panchang-service.md`)
- Plans should be detailed enough to execute without ambiguity
- Each task in the plan must include at least one validation test
- Include a complexity indicator at the top of each plan:
  - ✅ **Simple** — Single-pass executable, low risk
  - ⚠️ **Medium** — May need iteration, some complexity
  - 🔴 **Complex** — Break into sub-plans before executing

## Development Flow
1. **Plan** — Create a detailed plan and save it to `.agent/plans/`
2. **Build** — Execute the plan
3. **Validate** — Test and verify. Use browser testing where applicable via an appropriate MCP
4. **Iterate** — Fix any issues found during validation

## Progress
Check PROGRESS.md for milestone status. See `.agent/plans/09-program-todos.md` for the detailed task tracker.
