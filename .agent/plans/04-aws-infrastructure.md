# AWS Infrastructure Plan

## Approach: Minimal Cost MVP

Keep AWS usage to channel services that have no good free alternative (Connect for phone, End User Messaging Social for WhatsApp). Everything else runs on free tiers or locally.

- **Database and storage**: Supabase free tier (not Aurora/ElastiCache)
- **Compute**: Local dev first. For deployment, use Railway/Fly.io free tier, or EC2 free tier, or ECS with AWS free credits
- **AI**: Free LLM models via OpenRouter/HuggingFace (not Bedrock)
- **AWS free credits**: Claim and use for Connect, WhatsApp, and any compute needed

## AWS Services (Only What We Need)

### Channel services (AWS-only, use free credits)

- AWS End User Messaging Social for WhatsApp
- Amazon Connect for phone numbers, contact flows, queues
- Amazon Lex V2 for voice intent capture

### Compute (if deploying to AWS)

- EC2 free tier (t2.micro/t3.micro) or ECS Fargate with free credits
- Lambda for lightweight Connect hooks if needed

### Supporting (optional, only with free credits)

- SQS for reminder dispatch if needed (can start with in-process background tasks)
- S3 only if Supabase Storage limits are hit
- CloudWatch for basic monitoring
- Secrets Manager or SSM Parameter Store for credentials

## What Lives Outside AWS

| Concern | Service | Cost |
|---------|---------|------|
| Database | Supabase Postgres + pgvector | Free tier |
| File storage | Supabase Storage | Free tier |
| Auth | Supabase Auth | Free tier |
| LLM inference | OpenRouter / HuggingFace | Free models |
| Embeddings | HuggingFace or OpenRouter | Free models |
| Observability | LangSmith | Free tier |
| CI/CD | GitHub Actions | Free for public repos |
| Web frontend | Vercel | Free tier |

## Environment Strategy

- **Local dev**: FastAPI running locally, Supabase cloud free tier, no AWS needed
- **Staging/prod**: Deploy to cheapest option — Railway free tier, Fly.io, or EC2/ECS with AWS credits
- Only provision Connect and WhatsApp when ready for channel testing
- Web frontend deploys independently to Vercel free tier

## Connect Design

- One inbound devotional number
- Separate flows for onboarding, panchang, guru, and reminders
- Lambda hooks for backend calls
- Contact Lens enabled if within free credits

## WhatsApp Design

- Start Meta verification early (takes time)
- Use approved template messages for reminders outside the 24-hour window
- Normalize inbound events before they hit the orchestration layer
- Track delivery receipts and failures

## Deployment Tasks

- [ ] Set up Supabase project (Postgres, pgvector, Auth, Storage)
- [ ] Choose deployment target for FastAPI (Railway / Fly.io / EC2 / ECS)
- [ ] Claim AWS free credits
- [ ] Provision Connect instance and phone number
- [ ] Start WhatsApp Business setup and Meta verification
- [ ] Set up Lex V2 intents for Hindi and English voice
- [ ] Create GitHub Actions CI/CD pipeline (lint, test, deploy)
- [ ] Configure secrets (Supabase keys, OpenRouter API key, AWS credentials)
- [ ] Set up Vercel project for web frontend with environment variables

## Acceptance Criteria

- Inbound WhatsApp event reaches backend reliably
- Inbound phone contact can call backend and receive dynamic response
- Reminder jobs can be scheduled and delivered
- Web frontend deploys on every push to main via Vercel
- Total monthly cost stays under free tier limits for MVP testing
