# Web Frontend Plan

⚠️ **Medium** — May need iteration, some complexity

## Objective

Build a consumer-facing web application for the devotional assistant: a marketing landing page plus interactive panchang, AI guru chat, and reminder management — all connected to the existing FastAPI backend.

## Reference

puch.ai — India-first WhatsApp AI assistant. Takeaways:
- Next.js + Tailwind CSS + SSR/SSG
- Animated hero with rotating language examples
- Feature cards, conversation demos, FAQ, footer
- Mobile-first, India-optimised (fast on 4G, Hindi-first)

Our difference: devotional/spiritual aesthetic, saffron and gold palette, Devanagari support.

---

## Tech Stack

| Concern | Choice | Reason |
|---------|--------|--------|
| Framework | Next.js 14 (App Router) | SSG for landing page (SEO), CSR for interactive; same stack as puch.ai |
| Styling | Tailwind CSS | Low overhead, utility-first, fast iteration |
| Data fetching | TanStack Query (React Query) | Caching, background refresh, loading states |
| Auth | Supabase JS client | Phone OTP — no passwords; consistent with backend auth |
| i18n | next-intl | Next.js-native, supports Hindi, English, Gujarati |
| State | Zustand (lightweight) | Only for UI state like language preference and chat history |
| Hosting | Vercel free tier | Native Next.js support, GitHub deploy previews, generous limits |
| Icons | Lucide React | Lightweight, tree-shakeable |
| Fonts | Google Fonts: Inter (Latin), Noto Sans Devanagari (Hindi/Gujarati) | Free, subsetted, fast |

---

## Project Structure

```
web/
├── app/
│   ├── [locale]/
│   │   ├── page.tsx              # Landing page
│   │   ├── panchang/page.tsx     # Panchang viewer
│   │   ├── guru/page.tsx         # Guru chat
│   │   ├── reminders/page.tsx    # Reminder management
│   │   ├── about/page.tsx
│   │   ├── contact/page.tsx
│   │   └── auth/login/page.tsx
│   ├── api/                      # Next.js API routes (thin wrappers only — business logic stays in FastAPI)
│   │   └── revalidate/route.ts   # Cache revalidation hook
│   └── layout.tsx
├── components/
│   ├── landing/                  # Hero, Features, HowItWorks, DemoStrip, WhatsAppCTA, FAQ, Footer
│   ├── panchang/                 # PanchangCard, CitySearch, DatePicker
│   ├── guru/                     # ChatInterface, MessageBubble, CitationCard
│   ├── reminders/                # ReminderForm, SubscriptionCard
│   └── ui/                       # Shared: Button, Input, Card, Spinner, LanguageSwitcher
├── lib/
│   ├── api.ts                    # FastAPI client (typed fetch wrappers)
│   ├── supabase.ts               # Supabase browser client
│   └── hooks/                    # useAuth, usePanchang, useGuruChat
├── messages/
│   ├── en.json
│   ├── hi.json
│   └── gu.json
├── public/
│   ├── icons/                    # Favicon, PWA icons
│   ├── og/                       # OG images per page
│   └── manifest.webmanifest
├── styles/
│   └── globals.css               # Tailwind base + custom tokens
└── next.config.ts
```

---

## Design System

### Color tokens

```css
--color-saffron:    #FF9933;   /* Primary CTA, accents */
--color-maroon:     #8B0000;   /* Headlines, nav */
--color-gold:       #D4AF37;   /* Borders, decorative */
--color-cream:      #FFF8DC;   /* Page background */
--color-text:       #1A1A1A;   /* Body text */
--color-muted:      #6B6B6B;   /* Secondary text */
```

### Typography

- Headlines: `font-serif` — use a system serif for weight; pair with Noto Sans Devanagari for Hindi
- Body: Inter (clean, readable at small sizes on mobile)
- Hindi/Gujarati text: Noto Sans Devanagari — load as Google Font subset

### Motifs

- Subtle mandala SVG as hero background (CSS-animated, not heavy image)
- Lotus icon for features section
- Diya icon for reminders
- Om symbol tastefully as favicon / brand mark

---

## Landing Page Sections

### 1. Nav
- Logo (brand mark + "Devotional" wordmark in English and Devanagari)
- Links: Panchang | Ask Guru | About
- Language switcher (EN / हिं / ગુ) — updates locale
- CTA button: "Get Started" → `/auth/login`

### 2. Hero
- Headline (alternates between Hindi / English / Gujarati every 3 seconds)
  - Hindi: `आज का पंचांग और गुरु से पूछो`
  - English: `Today's Panchang & AI Guru Q&A`
  - Gujarati: `આજનો પંચાંગ અને ગુરુ Q&A`
- Subhead: "India's devotional assistant — WhatsApp, phone, or web"
- Two CTAs: `View Today's Panchang` (→ `/panchang`) + `Try on WhatsApp` (wa.me link)
- Right: animated chat bubble showing a sample panchang exchange
- Background: soft saffron gradient with mandala watermark

### 3. Features (4 cards)
| Icon | Title | Description |
|------|-------|-------------|
| 🌅 | Today's Panchang | Tithi, nakshatra, sunrise, festivals for any Indian city |
| 🙏 | AI Guru Q&A | Scripture-grounded answers with citations |
| 🔔 | Daily Reminders | Morning devotional digest on WhatsApp |
| 🌐 | 3 Languages | Hindi, English, Gujarati — switch anytime |

### 4. How It Works
1. Choose your city and language
2. Ask your devotional question or view today's panchang
3. Get grounded answers with source citations

### 5. Live Demo Strip
- Left: sample panchang output card for "Mumbai, today"
- Right: sample guru Q&A in Hindi with citation source shown

### 6. WhatsApp CTA
- "Access on WhatsApp anytime"
- QR code + phone number
- "Or try the web version" link

### 7. FAQ
- What is panchang?
- Which cities are supported?
- Are the answers from scripture?
- How do reminders work?
- Is it free?
- Which languages are supported?

### 8. Footer
- Logo + tagline
- Links: Panchang, Ask Guru, About, Contact
- Language switcher
- Social links
- "Built with care for Indian devotees"

---

## Panchang Page (`/panchang`)

### Behaviour
1. User lands — show city search (autocomplete from `/v1/cities/search`)
2. Browser geolocation prompt — pre-fill city if granted
3. On city select — fetch `/v1/panchang/today?city_id=&lang=` (public, no auth)
4. Show panchang card

### Panchang Card contents
- Date (with Vikram Samvat date)
- Tithi, Nakshatra, Yoga, Karana
- Sunrise / Sunset times
- Today's festivals (if any) — as badges
- "Subscribe to daily reminders" CTA

### URL sharing
- Route: `/panchang?city_id=mumbai&date=2026-03-27&lang=hi`
- OG image generated server-side showing city + tithi

---

## Guru Chat Page (`/guru`)

### Auth gate
- If not logged in → redirect to `/auth/login` with return URL
- Login: phone number → OTP via Supabase Auth (SMS)

### Chat UI
- Input field at bottom (auto-grow textarea)
- Submit on Enter (Shift+Enter for newline)
- Language auto-detected from profile preference (overrideable per session)
- Messages scroll up; latest at bottom
- Loading indicator: animated diya icon while waiting for guru response

### Message display
- User messages: right-aligned, saffron tint
- Guru responses: left-aligned, cream background
- Each guru response has a "Sources" toggle below it
- Citation card: source title, tradition, type, citation reference

### Refusal display
- Shown in muted text with a polite redirect suggestion

---

## Reminder Page (`/reminders`)

### Auth gate — same as guru page

### Content
- Current subscription card (if subscribed):
  - Time, language, city
  - Toggle on/off
  - Edit time / city
- "Subscribe" form (if not subscribed):
  - Preferred send time (time picker)
  - City (reuse city search component)
  - Language (dropdown)
  - WhatsApp number (pre-filled from profile if available)

Reminder delivery rule:

- Web manages reminder settings, but delivery is WhatsApp-only in v1

---

## Auth Flow (`/auth/login`)

1. User enters Indian mobile number (+91 prefix shown)
2. Supabase sends OTP via SMS
3. User enters 6-digit OTP
4. On success: Supabase session created → redirect to return URL or `/guru`
5. Profile upserted via `POST /v1/profile/upsert` with `channel_type = "web"`

---

## API Integration

The web frontend is a consumer of the FastAPI backend. No business logic lives in the web tier.

```typescript
// lib/api.ts

const API_BASE = process.env.NEXT_PUBLIC_API_URL; // e.g. https://api.devotional.app

export async function getPanchang(cityId: string, lang: string, date?: string) {
  const params = new URLSearchParams({ city_id: cityId, lang });
  if (date) params.set('date', date);
  const res = await fetch(`${API_BASE}/v1/panchang/today?${params}`);
  if (!res.ok) throw new Error('Panchang fetch failed');
  return res.json();
}

export async function askGuru(query: string, lang: string, token: string) {
  const res = await fetch(`${API_BASE}/v1/web/guru/answer`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${token}` },
    body: JSON.stringify({ query, language: lang }),
  });
  if (!res.ok) throw new Error('Guru API failed');
  return res.json();
}

export async function searchCities(query: string) {
  const res = await fetch(`${API_BASE}/v1/cities/search?q=${encodeURIComponent(query)}`);
  return res.json();
}
```

---

## i18n

Three locale files. Sample structure:

```json
// messages/en.json
{
  "nav": { "panchang": "Panchang", "guru": "Ask Guru", "about": "About" },
  "hero": {
    "headline": "Today's Panchang & AI Guru Q&A",
    "subhead": "India's devotional assistant — WhatsApp, phone, or web"
  },
  "panchang": { "title": "Today's Panchang", "selectCity": "Select your city" },
  "guru": { "placeholder": "Ask your devotional question...", "sources": "Sources" }
}
```

```json
// messages/hi.json
{
  "nav": { "panchang": "पंचांग", "guru": "गुरु से पूछो", "about": "हमारे बारे में" },
  "hero": {
    "headline": "आज का पंचांग और AI गुरु Q&A",
    "subhead": "भारत का भक्ति सहायक — WhatsApp, फोन, या वेब"
  }
}
```

---

## Performance Plan

- Landing page: statically generated (SSG) — no server needed at runtime
- Panchang page: ISR with 1-hour revalidation per city (panchang changes daily, not per-minute)
- Guru chat: fully client-side (no SSR needed)
- Images: `next/image` with WebP + AVIF, lazy load below fold
- Fonts: `next/font` with `display: swap`, subset only Hindi + Latin
- Bundle split: guru chat and auth components lazy-loaded (not in landing bundle)

---

## PWA

```json
// public/manifest.webmanifest
{
  "name": "Devotional Assistant",
  "short_name": "Devotional",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#FFF8DC",
  "theme_color": "#FF9933",
  "icons": [
    { "src": "/icons/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "/icons/icon-512.png", "sizes": "512x512", "type": "image/png" }
  ]
}
```

---

## Deployment

### Vercel setup
1. Connect GitHub repo (monorepo — Vercel root directory set to `web/`)
2. Build command: `next build`
3. Output: automatic (Next.js)
4. Environment variables:
   - `NEXT_PUBLIC_API_URL` — FastAPI backend URL
   - `NEXT_PUBLIC_SUPABASE_URL` — Supabase project URL
   - `NEXT_PUBLIC_SUPABASE_ANON_KEY` — Supabase anon key

### CI/CD
- Every push to `main` → Vercel production deploy
- Every PR → Vercel preview deploy with unique URL
- GitHub Actions: lint + type-check before deploy

---

## Tasks

### Setup
- [ ] Scaffold Next.js 14 project in `web/` directory with Tailwind and TypeScript
- [ ] Add next-intl with en/hi/gu locale files
- [ ] Add Supabase JS client (`@supabase/supabase-js`)
- [ ] Add TanStack Query provider
- [ ] Set up design tokens in `tailwind.config.ts` (saffron, maroon, gold, cream)
- [ ] Add Google Fonts (Inter + Noto Sans Devanagari) via `next/font`
- [ ] Configure Vercel project and environment variables

### Landing page
- [ ] Build Nav component with language switcher
- [ ] Build Hero section with animated headline rotation
- [ ] Build Features section (4 cards)
- [ ] Build How It Works section (3 steps)
- [ ] Build Demo Strip with sample panchang + guru exchange
- [ ] Build WhatsApp CTA section with QR code
- [ ] Build FAQ section (6 questions)
- [ ] Build Footer

### Panchang page
- [ ] Build CitySearch component with autocomplete
- [ ] Build PanchangCard component with all fields
- [ ] Connect to `GET /v1/panchang/today` API
- [ ] Add ISR (1-hour revalidation) for popular city pages
- [ ] Add shareable URL per city + date
- [ ] Add OG meta per city

### Guru chat page
- [ ] Build phone OTP auth flow (Supabase)
- [ ] Build ChatInterface component (input + message list)
- [ ] Build MessageBubble component (user vs guru styling)
- [ ] Build CitationCard component (source toggle)
- [ ] Connect to `POST /v1/web/guru/answer` API

### Reminder page
- [ ] Build SubscriptionCard (view + toggle active subscription)
- [ ] Build ReminderForm (time picker, city, language, WhatsApp number)
- [ ] Connect to `/v1/reminders/subscribe` and `/v1/reminders/unsubscribe`

### Quality
- [ ] Add OG images and sitemap.xml for SEO
- [ ] Add PWA manifest and service worker (offline panchang cache)
- [ ] Run Lighthouse mobile audit — target score ≥ 85
- [ ] Test on Android Chrome (primary device for India users)
- [ ] Add error boundaries and loading skeletons throughout

---

## Validation Tests

| Test | Pass Criteria |
|------|---------------|
| Landing page loads | FCP ≤ 2.5s on simulated 4G mobile |
| Panchang without auth | City selected → panchang card shown, no login required |
| Guru chat auth gate | Unauthenticated visit → redirect to `/auth/login` |
| Phone OTP login | OTP received and accepted → session created → return to guru page |
| Guru Q&A | Question submitted → answer with ≥1 citation shown within 10s |
| Reminder subscribe | Form submitted → subscription card shown with correct details |
| Language switch | Switching locale → all visible strings change language |
| Mobile layout | All pages render correctly on 375px width viewport |
| Vercel deploy | Push to main → production deployment completes with no errors |

---

## Acceptance Criteria

- Web visitor can view today's panchang for any city without an account
- Web visitor can log in via phone OTP (Supabase) in under 60 seconds
- Web user can ask a guru question and receive a cited answer
- Web user can subscribe to daily reminders
- All text renders correctly in Hindi and Gujarati (Devanagari fonts load)
- Lighthouse mobile performance score ≥ 85
- Landing page is indexable by search engines (SSG, proper meta tags)
