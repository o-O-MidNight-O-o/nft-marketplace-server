# nft-marketplace-server

A Django + MongoEngine backend split into 4 microservices.

## Services & ports
| Service       | Folder        | Default port |
|--------------|---------------|--------------|
| Auth         | `auth/`        | `3434` |
| Collections  | `collections/` | `3435` |
| Events       | `events/`      | `3436` |
| Shop         | `shop/`        | `3437` |

## Tech stack
- Django
- Django REST Framework
- MongoDB via MongoEngine
- `django-environ` for environment variables
- Optional: Nginx templates included under `*/conf/`

## Requirements
- Python 3.x
- MongoDB (local or remote)

## Install (local dev)
From repo root:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
## Environment variables
Each service has its own env file at:
- auth/nft_mp/.env
- collections/nft_mp/.env
- events/nft_mp/.env
- shop/nft_mp/.env

## Quick start (after install)
Create them from the examples:
```bash
cp auth/nft_mp/.env.example auth/nft_mp/.env
cp collections/nft_mp/.env.example collections/nft_mp/.env
cp events/nft_mp/.env.example events/nft_mp/.env
cp shop/nft_mp/.env.example shop/nft_mp/.env
```

Common variables used by all services:
- DEBUG (true/false)
- SECRET_KEY
- ALLOWED_HOSTS

Some services also call other services (verify endpoints), configured via extra variables in their .env.example.

## Run (manual)
Open 4 terminals
```bash
cd auth && python manage.py runserver 0.0.0.0:3434
cd collections && python manage.py runserver 0.0.0.0:3435
cd events && python manage.py runserver 0.0.0.0:3436
cd shop && python manage.py runserver 0.0.0.0:3437
```

## Run with PM2 (optional)
The repo includes app.sh which starts each service using PM2:
```bash
bash app.sh
```
PM2 names:
- nft-marketplace-server-auth
- nft-marketplace-server-collections
- nft-marketplace-server-events
- nft-marketplace-server-shop

## Nginx templates (optional)
Each service has Nginx templates in:
- <service>/conf/example.com (HTTP)
- <service>/conf/example.com.conf (HTTPS)
These are templates and require real domains + cert paths before production use.

## Deployment note
The `*/conf/example.com(.conf)` files are nginx templates for subdomains:
- `auth.example.com`
- `collections.example.com`
- `events.example.com`
- `shop.example.com`

They reference Let’s Encrypt certificate paths and `/srv/nft-server/...` for `/static/` and `/media/`.
Adjust paths/domains before production.

### Notes
This repo uses django-rest-framework-mongoengine (older dependency). If you run into compatibility issues with newer Django/DRF versions, pin versions accordingly or refactor to a maintained approach.

runserver is development-only; for production use a proper WSGI server (e.g., gunicorn) behind Nginx.