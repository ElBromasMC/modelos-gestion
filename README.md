# Gestion de horarios

## Prerequisites

- Podman and Podman Compose

## .env file example

```shell
# Env for the application
SESSION_SECRET="your-secret-key-at-least-32-characters-long"

# Seeder
ADMIN_USERNAME="admin"
ADMIN_EMAIL="admin@alc-ti.com"
ADMIN_PASSWORD="123456"
```

## Live reload (development)

```shell
bin/live-dev
```

## Run (production)

```shell
bin/up-prod
```

