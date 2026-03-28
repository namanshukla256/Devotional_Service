# Testing, Rollout, And Launch Plan

## Test Strategy

### Functional tests

- onboarding flow
- profile updates
- panchang queries
- guru answers
- reminder subscribe and unsubscribe
- channel-specific fallback behavior
- web UI interactions (panchang page, guru chat, reminder signup)

### Language QA

- Hindi and English full regression
- Gujarati WhatsApp review
- sacred-term glossary consistency
- script and transliteration checks

### Knowledge QA

- citation presence
- correct refusal behavior
- consistency across repeated questions
- tradition-sensitive answer labeling

### Channel QA

- WhatsApp inbound and outbound behavior
- template-message flows
- Connect flow transitions
- Lex intent recognition and fallback
- web frontend cross-browser and mobile responsiveness

## Rollout Phases

### Phase 0: internal dry run

- staff-only testing
- seeded users
- mock reminder sends
- web frontend accessible at staging URL

### Phase 1: alpha

- small known devotional user group
- limited cities
- daily review of all guru answers
- web panchang page live but unindexed

### Phase 2: beta

- wider city coverage
- production reminder schedules
- monitored phone access
- web frontend publicly accessible

### Phase 3: launch

- public WhatsApp access
- phone access with clear hours and expectations
- content and ops review cadence
- web frontend indexed and marketed

## Exit Criteria Per Phase

### Alpha to beta

- panchang accuracy validated on golden set
- reminder delivery above target
- no unresolved safety incidents
- acceptable response latency

### Beta to launch

- ops runbooks complete
- dashboards complete
- staff trained on review process
- support escalation path documented
- web frontend passes mobile performance audit

## Launch Checklist

- [ ] WhatsApp verification complete
- [ ] Production Connect number and flows ready
- [ ] Production secrets and KMS configured
- [ ] Golden datasets approved
- [ ] Reminder templates approved
- [ ] Admin UI or operator tooling ready
- [ ] Incident runbooks ready
- [ ] Content review owners assigned
- [ ] Web frontend deployed to production on Vercel
- [ ] Web frontend SEO meta tags and OG images set
- [ ] Web frontend accessible on mobile devices

## Acceptance Criteria

- Launch does not depend on manual debugging of every request
- Product and ops teams can distinguish content issues, channel issues, and backend issues quickly
