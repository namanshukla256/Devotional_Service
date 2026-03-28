# Database Migrations

These SQL files target Supabase Postgres for the backend schema defined in the planning docs.

## Apply the initial schema

1. Create a Supabase project manually.
2. Open the SQL editor or connect with `psql`.
3. Apply `migrations/0001_initial_schema.sql`.
4. Seed `cities` and `content_sources` from the local seed data before running the full backend against Postgres.

The application currently runs against in-memory repositories for local development. The migration files are ready for the repository swap to Supabase-backed implementations.
