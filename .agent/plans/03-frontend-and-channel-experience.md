# Frontend And Channel Experience Plan

## Channels

User-facing surfaces:

- WhatsApp (primary engagement channel)
- Phone via Amazon Connect
- Consumer web app (landing page + interactive features)
- Internal ops / admin interface

---

## WhatsApp Experience

### Design principles

- Text-first
- Quick replies and short menus
- Minimal friction to first value
- Strong defaulting from stored profile

### Message templates

- onboarding greeting
- language selection
- city capture
- panchang response
- guru answer
- reminder confirmation
- reminder daily digest
- unsupported question fallback

### Quick actions

Primary quick actions after onboarding:

- `Today's Panchang`
- `Festival / Vrat`
- `Ask Guru`
- `Set Reminder`

Panchang follow-up actions:

- `More Detail`
- `Ask Guru`
- `Set Reminder`
- `Change City`

Guru follow-up actions:

- `Show Sources`
- `Ask Another`
- `Today's Panchang`
- `Set Reminder`

Reminder settings actions:

- `6:30 AM`
- `Change Time`
- `Change City`
- `Stop Reminder`

Quick-action rules:

- Keep the first screen focused on the four core intents only.
- Use short labels that work in Hindi, English, and Gujarati without truncation.
- Put settings actions behind a follow-up screen instead of the main menu.
- When more than four actions are needed, use a list-style menu rather than adding more buttons.

### WhatsApp tasks

- [ ] Write template library for Hindi, English, and Gujarati
- [x] Design quick-reply flows for core intents
- [ ] Define continuation prompts for long guru answers
- [ ] Define opt-in and opt-out language for reminders

---

## Phone Experience

### Design principles

- Structured menu plus natural-language capture
- Short spoken responses
- Offer to continue on WhatsApp when answers are long
- Never overload the caller with doctrinal detail

### Phone flow tree

- greeting
- language selection
- panchang
- festival info
- ask guru
- reminders
- repeat or end call

### Phone menu tree

1. Greeting
   `Welcome to Devotional Assistant. For Hindi, press 1. For English, press 2.`
2. Main menu
   `Press 1 for today's panchang. Press 2 for festival or vrat information. Press 3 to ask Guru. Press 4 for reminder help on WhatsApp. Press 9 to repeat.`
3. Panchang branch
   - Use saved city if one exists
   - Else ask the caller to say or choose a supported city
   - Read a short panchang summary
   - Offer repeat, main menu, or WhatsApp continuation
4. Festival or vrat branch
   - Ask `today` or `upcoming`
   - Return one concise factual answer
   - Offer guru follow-up or main menu
5. Ask Guru branch
   - Capture the spoken question
   - Return a short grounded answer
   - Speak one source reference when possible
   - Offer WhatsApp continuation for longer answers
6. Reminder branch
   - Explain that reminders are managed on WhatsApp in v1
   - Offer a WhatsApp handoff message or return to main menu

### Phone fallback tree

- No input once: reprompt with the same choices
- No input twice: shorten to the top two choices plus repeat
- No input three times: end politely
- Low ASR confidence: confirm once, then fall back to keypad or top-city selection
- Unsupported city: offer the supported city list and recommend WhatsApp for easier selection
- Unsupported or unsafe query: refuse briefly and redirect to panchang, festival info, or WhatsApp
- Guru answer too long: provide the short answer and offer WhatsApp continuation

### Phone tasks

- [ ] Draft Hindi and English IVR copy
- [ ] Define Lex intents and utterances
- [ ] Define SSML formatting rules for sacred terms and time expressions
- [x] Decide how to handle city disambiguation by voice

---

## Consumer Web App

### Goals

- Serve as the public marketing and discovery surface
- Let users access panchang and guru Q and A directly in the browser
- Onboard users to WhatsApp or reminder subscriptions from the web
- SEO-friendly so the service is discoverable through search

### Reference

Inspired by puch.ai (Next.js, Tailwind, card-based layout, animated hero, mobile-first). Our version uses a devotional aesthetic: saffron, gold, deep maroon, cream tones.

### Tech stack

- **Framework**: Next.js (React) — SSG for marketing pages, CSR for interactive features
- **Styling**: Tailwind CSS
- **State / data fetching**: TanStack Query (React Query)
- **Auth**: Supabase JS client (phone OTP — no passwords needed for India)
- **i18n**: next-intl — Hindi, English, Gujarati
- **Hosting**: Vercel free tier

### Pages and routes

| Route | Description | Auth |
|-------|-------------|------|
| `/` | Landing page | Public |
| `/panchang` | Interactive panchang viewer | Public |
| `/guru` | AI guru chat interface | Auth required |
| `/reminders` | Reminder subscription management | Auth required |
| `/about` | About the service | Public |
| `/contact` | Contact and WhatsApp CTA | Public |
| `/auth/login` | Phone OTP login | Public |

### Landing page sections (in order)

1. **Nav** — logo, language switcher, nav links (Panchang, Ask Guru, About), "Get Started" CTA
2. **Hero** — tagline in Hindi, English, and Gujarati with rotating animation, WhatsApp QR code, "Try on web" button, soft mandala or diya background
3. **Features** — 4 cards: Today's Panchang, AI Guru Q and A, Daily Reminders, Multi-Language
4. **How it works** — 3 steps: Choose language, Ask your question, Get grounded answers
5. **Live demo strip** — sample panchang output and a guru Q and A conversation in Hindi
6. **WhatsApp CTA** — "Chat with us on WhatsApp" with QR code and phone number
7. **FAQ** — 5 to 6 common devotional and product questions
8. **Footer** — links, language options, social handles

### Panchang page (`/panchang`)

- City search or select (autocomplete via `/v1/cities/search`)
- Language selector (Hindi, English, Gujarati)
- Today's panchang card: tithi, nakshatra, yoga, karana, sunrise, sunset, festivals
- Shareable link per city and date
- `Subscribe to daily reminders` CTA at bottom

Panchang page layout:

1. Sticky search bar with city selector, date selector, and language switcher
2. Header row with city, Gregorian date, and share button
3. Primary card with large tithi value and optional festival badge
4. Secondary detail grid with nakshatra, yoga, karana, sunrise, and sunset
5. Footer CTA row with `Set Reminder` and `Ask Guru`

Shareable URL format:

- Canonical pattern: `/panchang?city_id=mumbai&date=2026-03-27&lang=hi`
- `city_id` must use the backend canonical city identifier
- `date` uses `YYYY-MM-DD`
- `lang` uses `en`, `hi`, or `gu`
- Unknown or missing params fall back to today's date and the user's current locale

### Guru chat page (`/guru`)

- Phone OTP login gate (Supabase Auth)
- Chat interface: user types question, assistant replies with citations
- Language displayed matches the user's preferred language
- Citations shown as collapsible source cards below each answer
- Refusals shown with clear, polite explanation

Guru chat layout:

1. Intro panel with two or three starter prompts
2. Message thread with user messages right-aligned and guru answers left-aligned
3. Fixed composer at the bottom with language-aware placeholder text
4. Citation toggle directly under each guru answer

Citation card format:

- Source title
- Tradition badge
- Source type badge
- Citation reference such as verse, chapter, or source URL

Guru answer states:

- Loading state uses a short devotional progress indicator
- Refusal state uses muted styling plus a redirect suggestion
- Error state asks the user to retry or switch to a shorter query

### Reminder page (`/reminders`)

- Auth required
- Shows active subscription (time, language, city)
- Toggle on or off, change time, change city
- WhatsApp number is required for delivery in v1; the web page is only the management surface

### Design system

| Token | Value |
|-------|-------|
| Primary saffron | `#FF9933` |
| Deep maroon | `#8B0000` |
| Gold accent | `#D4AF37` |
| Background cream | `#FFF8DC` |
| Body text | `#1A1A1A` |
| Font (Latin) | Inter or Nunito (Google Fonts) |
| Font (Devanagari) | Noto Sans Devanagari (Google Fonts) |

### Performance targets

- Lighthouse mobile score >= 85
- First Contentful Paint <= 2.5s on 4G
- Lazy-load guru chat and auth — keep landing page bundle small
- PWA manifest so Android users can `Add to home screen`

### Web tasks

- [ ] Scaffold Next.js project with Tailwind and next-intl
- [ ] Add Supabase JS client and phone OTP auth flow
- [ ] Build landing page with all sections
- [ ] Build panchang page with city search and daily card
- [ ] Build guru chat page with citation display
- [ ] Build reminder management page
- [ ] Add i18n string files for Hindi, English, Gujarati
- [ ] Configure Vercel project and environment variables
- [ ] Add OG meta tags and sitemap for SEO
- [ ] Run Lighthouse audit and hit performance targets

---

## Internal Admin UI

### Minimum v1 goals

- search users and sessions
- inspect guru answers and citations
- review low-confidence or refused cases
- manage reminder subscriptions
- inspect channel delivery failures

### Recommended implementation

- Next.js app or a simple server-rendered internal UI
- basic RBAC
- read-heavy dashboards
- no complex custom design system needed for v1

### Admin UI tasks

- [ ] Define key screens and operator workflows
- [ ] Create review queue design
- [ ] Create reminder delivery dashboard
- [ ] Add source and content registry views

---

## Acceptance Criteria

- New user reaches first successful panchang answer in under 5 interaction turns on WhatsApp
- Phone caller reaches first successful panchang answer in under 90 seconds
- Web visitor can view today's panchang for any supported city without logging in
- Web user can ask a guru question and receive a cited answer after phone OTP login
- Internal operator can inspect a guru answer and its supporting sources in one screen
