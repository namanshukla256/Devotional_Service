# AI Guru Knowledge And Guardrails

## Objective

Deliver devotional answers that feel warm and useful without drifting into unsupported claims, sectarian conflict, or unsafe guidance.

## Knowledge Strategy

### Approved source classes

- primary scripture excerpts and translations
- approved commentary or explanatory texts
- trusted festival and observance reference material
- editorially prepared devotional FAQs

### Source metadata

- title
- language
- tradition or lineage
- source type
- citation URL or canonical reference
- approval status
- last reviewed date

## Retrieval Policy

- retrieve only from approved sources
- require source snippets for spiritual or scriptural answers
- if retrieval confidence is weak, refuse or narrow the answer
- separate devotional knowledge from generic utility responses

## Answer Modes

### Mode 1: factual devotional lookup

- use for panchang, festival, observance, and term definition questions
- concise answer plus optional detail

### Mode 2: scripture-grounded explanation

- use for `what does X mean`, `why is Y observed`, `who is Z`
- answer with citations and tradition notes if needed

### Mode 3: refusal or redirection

- use for personalized predictions, health claims, legal advice, financial advice, or harmful content
- redirect to safe devotional alternatives

## Persona Rules

- respectful and humble
- never claim spiritual authority
- avoid guaranteeing blessings, outcomes, or miracles
- acknowledge tradition differences instead of flattening them

## Guardrail Rules

- no personalized astrology or destiny claims in v1
- no ritual prescriptions that could cause harm
- no political or sectarian escalation
- no fabricated quotes, verses, or references
- no answer without evidence for scriptural questions

## Model And Retrieval Implementation

### LLM for guru answers

- **Primary**: Free models via OpenRouter (Llama 3, Mistral, Gemma) or HuggingFace Inference API
- Use LangChain for orchestration — makes it easy to swap models via provider config
- Model selection criteria: good multilingual support (Hindi, English, Gujarati), instruction following for citation requirements
- Keep model ID configurable in env vars so models can be swapped without code changes

### Embedding model

- Free embedding models via HuggingFace (e.g., `sentence-transformers/all-MiniLM-L6-v2` or a multilingual variant)
- Store embeddings in Supabase Postgres with pgvector extension

### Retrieval strategy

- Build a simple RAG pipeline: chunk documents → embed with free model → store in Supabase pgvector → similarity search → feed context to LLM
- Use LangChain's retrieval chain or build a minimal custom pipeline
- Keep the retrieval provider abstracted in `app/providers/retrieval.py` so the implementation can be upgraded later

### Guardrails implementation

- **Application-level guardrails** in `app/services/guru.py`: the refusal rules defined in this plan (no astrology, no health claims, no fabricated quotes, etc.) as pre-/post-processing
- Prompt-based safety instructions to the LLM for baseline content filtering
- No paid guardrail services for MVP — rely on prompt engineering and post-processing

## Content Operations

- curate seed corpus before model work begins
- maintain approval workflow for new sources
- maintain language-specific glossary for sacred terms (Hindi, English, Gujarati)
- add human review queue for low-confidence or sensitive answers

## Tasks

- [ ] Define seed corpus and ownership
- [x] Define citation format for WhatsApp, phone, and web
- [ ] Build query classification taxonomy
- [ ] Write refusal templates per language
- [ ] Create review workflow for questionable answers
- [ ] Create glossary for sacred terms and transliteration rules
- [ ] Set up OpenRouter or HuggingFace API access for free LLM models
- [ ] Choose and test multilingual embedding model (HuggingFace)
- [ ] Build RAG pipeline: chunking, embedding, pgvector storage, similarity search
- [ ] Implement prompt-based guardrails and post-processing safety checks
- [ ] Create LangChain retrieval chain or custom pipeline in `app/providers/retrieval.py`

## Acceptance Criteria

- Scriptural answers include traceable citations
- Unsafe or unsupported queries are refused consistently
- Same question does not produce contradictory answers across channels without an explicit tradition note
