# Database Schema Migrations (Alembic)

This directory is designated for Alembic database migrations. To initialize a migration environment run:

```bash
alembic init migrations
```

And configure `env.py` to reference `app.database.postgres.Base` and `settings.DATABASE_URL`.
