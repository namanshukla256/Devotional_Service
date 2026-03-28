# Features And User Journeys

## Product Decisions

### V1 scope boundaries

Included in v1:

- WhatsApp-first onboarding with language and city capture
- Daily panchang for supported cities
- Festival, vrat, tithi, nakshatra, and devotional concept lookup
- AI guru answers grounded in approved sources with citations or refusal
- Daily reminder subscription and management
- Public web panchang, authenticated web guru chat, and web reminder management
- Phone support for panchang, festival lookup, and short guru answers in Hindi and English

Excluded from v1:

- Personalized astrology, kundli, muhurta, matchmaking, or prediction flows
- Bhajan catalog, streaming, or media-heavy experiences
- Human escalation, live pundit calls, or counseling workflows
- Cross-channel identity linking between WhatsApp and phone
- Web-only reminder delivery
- Gujarati voice support on phone

### Languages and city coverage

Channel language coverage:

| Channel | English | Hindi | Gujarati |
|---------|---------|-------|----------|
| WhatsApp | Yes | Yes | Yes |
| Web | Yes | Yes | Yes |
| Phone | Yes | Yes | No |

Launch city coverage:

- Ahmedabad
- Bengaluru
- Delhi
- Hyderabad
- Jaipur
- Kolkata
- Mumbai
- Varanasi

City handling rules:

- WhatsApp and web use free-text entry with ranked city suggestions.
- Phone uses saved city first, then a short spoken city menu or disambiguation prompt.
- Unsupported cities return a polite fallback and ask the user to pick one of the supported cities.
- New cities are added only after provider validation; the UI and API should use canonical `city_id` values.

### Devotional tone and persona

Persona:

- A respectful devotional guide
- Warm, calm, and concise
- Helpful without claiming spiritual authority
- Neutral across traditions unless the source is tradition-specific

Voice rules:

- Answer first, then cite the source, then offer one next step
- Prefer plain devotional language over sermon-style writing
- Acknowledge tradition differences explicitly when they matter
- Never promise blessings, guaranteed outcomes, or miracle certainty
- Refuse unsafe, personalized, or unsupported requests without sounding abrupt

Persona examples:

- Panchang style: `Mumbai for today: Ekadashi tithi, Rohini nakshatra, sunrise at 6:18 AM, sunset at 6:47 PM. Would you like the festival note or a daily reminder?`
- Guru style: `In the Bhagavad Gita, karma yoga emphasizes acting sincerely without attachment to the result. I can also show the verse reference if you want.`
- Refusal style: `I can't guide personalized astrology or predict outcomes. I can still explain the spiritual meaning of this observance from approved sources.`

### Reminder format and timing

Reminder delivery rules:

- One reminder per active subscription per day
- Delivery channel is WhatsApp only in v1, even when configured from the web
- Default delivery time is `06:30` local time
- User-selectable times are `05:30` to `08:30` local time in 30-minute increments
- If the reminder cannot be delivered, retry using the outbound retry policy; do not send duplicates

Reminder content order:

1. Greeting with weekday, date, and city
2. Tithi and nakshatra
3. Sunrise and sunset
4. Festival or vrat note when relevant
5. One short devotional prompt or CTA

Reminder example:

`Pranam. Mumbai, Tuesday: Ekadashi tithi, Rohini nakshatra, sunrise 6:18 AM, sunset 6:47 PM. Today observes Papankusha Ekadashi. Reply ASK GURU or TODAY for more.`

## V1 Feature Set

### Core features

- Today's panchang by city
- Festival, vrat, tithi, and devotional fact lookup
- AI guru Q and A with citations
- Daily devotional reminder subscription
- Language selection and profile memory

### Secondary features

- Follow-up prompts like `tell me more`, `listen in Hindi`, `show source`
- Quick actions for `today`, `festival`, `ask guru`, and `reminders`
- Graceful fallback for unsupported questions

### Phase 2 features

- Bhajan audio clips and playlists
- Voice-note intake on WhatsApp
- Temple or community ops add-ons
- Live human escalation

## Entry Points

### WhatsApp

- Organic inbound message
- QR code
- Click-to-WhatsApp links
- Reminder re-engagement messages

### Phone

- Inbound call to devotional number
- Menu-based routing
- Intent capture through Lex

### Web

- Direct landing page visit
- Search engine discovery
- WhatsApp QR code -> web fallback
- Shareable panchang links

## Primary User Journeys

### Journey 1: First-time WhatsApp user

1. User sends `Hi`
2. System greets and asks for language
3. System asks for city
4. System presents quick actions
5. User selects panchang or guru
6. System answers and offers reminder opt-in

### Journey 2: Repeat WhatsApp panchang query

1. User asks `Aaj ka panchang`
2. System uses saved city and language
3. System returns concise panchang summary
4. System offers more detail or reminder setup

### Journey 3: AI guru query

1. User asks spiritual question
2. System classifies query
3. Retrieval runs against approved corpus
4. System answers with citations
5. If sources are weak, system declines or narrows the answer

### Journey 4: Reminder subscription

1. User asks for daily reminder
2. System confirms language, city, and preferred send time
3. System stores subscription
4. Scheduler delivers daily devotional digest

### Journey 5: Phone panchang flow

1. Caller hears greeting and language menu
2. Caller asks for today's panchang
3. Lex extracts intent
4. Backend resolves city and returns summary
5. Connect plays the response and offers WhatsApp continuation if needed

### Journey 6: Phone guru flow

1. Caller chooses `Ask Guru`
2. Caller speaks question
3. Speech is transcribed
4. Backend retrieves grounded answer
5. System speaks a concise response
6. Long answers are shortened, or the user is invited to continue on WhatsApp

### Journey 7: Web panchang viewer

1. User visits the website
2. Selects city and language on the panchang page
3. Views today's tithi, nakshatra, sunrise, sunset, and festivals
4. Optionally shares the panchang or signs up for daily reminders

### Journey 8: Web guru chat

1. User navigates to the Guru Q and A page
2. Types a devotional question in Hindi, English, or Gujarati
3. System returns a grounded answer with citations
4. User can follow up or browse related topics

## UX Rules

- Keep devotional tone respectful, calm, and simple
- Answer in the user's chosen language unless they switch
- Start concise, then offer expansion
- Never present uncertain scriptural claims as facts
- Use explicit disclaimers when traditions differ

## Unsupported Or Restricted Queries

- Personalized astrology or predictions
- Medical, legal, or financial advice
- Sectarian attacks or superiority claims
- Harmful ritual instructions
- Claims of miracle certainty or guaranteed outcomes

## Canonical Feature Formats

### Panchang output format

Canonical field order:

1. City and date header
2. Tithi
3. Nakshatra
4. Yoga
5. Karana
6. Sunrise and sunset
7. Festival or vrat note if available
8. One follow-up CTA

Channel rendering:

- WhatsApp: 5 to 7 short lines, no paragraph blocks, CTA buttons or short replies after the summary
- Phone: 20 to 30 second spoken summary with tithi, nakshatra, sunrise, and major festival only
- Web: card layout with tithi as the visual anchor and the remaining fields in a structured grid

### Guru answer format with citations

Canonical answer sections:

1. Direct answer in 1 short paragraph
2. Tradition note only when needed
3. `Sources` section with 1 to 3 citations
4. One follow-up suggestion

Citation rules:

- Every spiritual or scriptural answer must cite at least one approved source
- WhatsApp shows short inline citations such as `Source: Bhagavad Gita 2.47`
- Web shows expandable citation cards with title, tradition, source type, and citation reference
- Phone speaks one concise source reference and offers WhatsApp for fuller follow-up

## Resolved Decisions

- WhatsApp and web use free text plus city suggestions; phone relies on saved city first
- Daily reminders use the fixed format and time window defined above
- Quick actions, phone menu design, and web layout decisions are defined in `.agent/plans/03-frontend-and-channel-experience.md`
