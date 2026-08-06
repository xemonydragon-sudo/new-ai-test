# Troubleshooting

- Provider returns placeholder text: configure the matching API key in `.env`.
- Database connection fails: ensure PostgreSQL is running and `DATABASE_URL` matches compose credentials.
- Frontend cannot reach backend: configure a dev proxy or deploy behind the same reverse proxy.
