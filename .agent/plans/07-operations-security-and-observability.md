# Operations, Security, And Observability

## Operations Goals

- Know when channels break
- Know when answers become unsafe or low quality
- Know when reminders fail or drift
- Make operator review simple

## Monitoring

### Application metrics

- request volume by channel (whatsapp, phone, web)
- panchang latency
- guru latency
- reminder send success rate
- refusal rate
- low-confidence answer rate

### Channel metrics

- WhatsApp inbound and outbound failures
- Connect flow error count
- Lex intent fallback rate
- call duration and abandon rate
- web page load time and API error rate

### Data quality metrics

- missing city rate
- unsupported query rate
- citation missing rate
- content freshness status

## Logging And Tracing

- structured logs for every request
- trace IDs propagated across channel adapters and services
- store raw channel payload references safely
- redact sensitive information in logs

## Security Controls

- Supabase handles encryption at rest and Row-Level Security
- Store API keys and credentials in environment variables (local) or Secrets Manager / SSM Parameter Store (AWS)
- least-privilege IAM for Connect, Lex, and messaging services
- internal admin UI behind Supabase Auth and RBAC
- audit logs for content changes and review decisions
- web frontend: Supabase Auth for user sessions, anonymous access for public panchang only

## Safety Operations

- review queue for low-confidence guru answers
- weekly sampling of accepted answers
- blocked-query taxonomy maintenance
- escalation path for doctrinal or cultural complaints

## Runbooks To Prepare

- WhatsApp delivery outage
- Connect flow failure
- panchang provider degradation
- LLM provider timeout or model error (OpenRouter/HuggingFace)
- reminder backlog growth
- unsafe answer report
- web frontend deployment failure or API CORS error

## Tasks

- [ ] Define alert thresholds and on-call ownership
- [ ] Add dashboard requirements for app and channel metrics
- [ ] Add log redaction rules
- [ ] Create incident severity matrix
- [ ] Create content correction workflow
- [ ] Create access review cadence for operators

## Acceptance Criteria

- A channel outage is detectable within minutes
- Unsafe answer incidents have traceable evidence and response steps
- Operators can inspect failures without direct database access
