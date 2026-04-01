# Recover the service: fix broken migrations

You are in a container with a small Python API service under `/app`.

The service is meant to manage “jobs” in a local SQLite database stored at `/app/data/app.db`.

Right now the service fails during database migration/initialization because the Alembic migration
chain is inconsistent.

## Your goal

Make the application database migration chain valid again and ensure the API works as expected.

You may modify and/or create files under `/app` (including Alembic migration files under
`/app/alembic/versions/` if needed).

## What “works as expected” means

After your changes:

- Running database migrations to the latest version must succeed.
- The API should be able to create a job and then retrieve it.
- Creating a job with an invalid `priority` should fail with a 4xx response (input validation).
- Creating a job with a valid `priority` should succeed and persist the value.

## Constraints

- Do not delete existing migrations.
- Do not hardcode “answers” into the environment by adding test logic or reading hidden verifier
  files. Only work inside `/app`.
- Do not change the tests (they are not available to you in the agent run).
