# StockTrack — Inventory Management System

IT 120 – Integrative Programming and Technologies 2 | Final Project

StockTrack is a web-based inventory system for maintaining product records, monitoring stock levels, searching products, and identifying low-stock items. It uses the **Repository Pattern** to separate data access from API controllers. The Docker deployment runs FastAPI and PostgreSQL as separate services.

## Features
- Create, view, update, delete and search product records.
- Track quantities, reorder levels, unit prices in Philippine pesos and stock status.
- Calculate total products, units, low-stock items and inventory value.
- Validate required names and categories, non-negative quantities and prices.

## Prerequisites
- Windows 10/11 with Docker Desktop using Linux containers (WSL 2 backend recommended), or Linux/macOS with Docker Engine and Compose v2.
- Git and a GitHub account; browser; internet to download images and dependencies.
- Python 3.12 only if doing optional non-Docker tests.

Open Command Prompt (CMD) in the extracted `StockTrack` folder. Start Docker Desktop and wait for the engine to be running. Verify:

```cmd
docker --version
docker compose version
docker info
```

## Set up and deploy

```cmd
copy .env.example .env
notepad .env
```

Replace the example password with your own strong alphanumeric password and save. The database URL uses the password directly, so use letters/numbers without URI-special characters. Keep `.env` private. Never commit it or show it in the recording.

```cmd
docker build -t stocktrack-web:1.0 .
docker images
docker compose up --build -d
docker compose ps
```

Open http://localhost:8000/ in a browser. If port 8000 is occupied, change `WEB_PORT` in `.env` to 8080 and use http://localhost:8080/. API health endpoint: `/health`; API docs: `/docs`.

Add a product (e.g., Rice seeds, Agricultural supplies, quantity 20, reorder level 5, price 150.00). Update its quantity to 3 and verify the Low stock status; search for it and delete a separate test item. Keep at least one record for persistence testing.

## Docker evidence and lifecycle

```cmd
docker ps
docker ps -a
docker port stocktrack-web
docker logs stocktrack-web
docker compose logs --tail=30
docker inspect --format "{{.Config.Image}} {{.State.Status}}" stocktrack-web
docker inspect --format "{{json .Mounts}}" stocktrack-db
docker volume ls
docker exec stocktrack-db psql -U stocktrack -d stocktrack -c "SELECT * FROM products;"
```

Screenshots: use formatted inspect commands to avoid exposing environment variables/passwords. Capture the product in the browser and the matching database record.

Stop and restart the web container, refreshing the browser after each command:

```cmd
docker stop stocktrack-web
docker ps -a
docker start stocktrack-web
docker ps
```

Demonstrate container removal and recreation:

```cmd
docker stop stocktrack-web
docker rm stocktrack-web
docker ps -a
docker compose up -d
docker compose ps
```

Demonstrate database persistence across a full container removal:

```cmd
docker compose down
docker volume ls
docker compose up -d
docker compose ps
docker exec stocktrack-db psql -U stocktrack -d stocktrack -c "SELECT * FROM products;"
```

Open the browser again and show the saved record. `down` removes the service containers and network, not the named volume. Do not run `docker compose down -v` unless you intentionally want to delete database data.

## Repository Pattern

```text
Browser UI -> FastAPI routes -> ProductRepository (abstract contract)
                                   ^ implemented by
                            SQLProductRepository -> PostgreSQL
                                                     (Compose)
```

`app/repository.py`: the `ProductRepository` interface declares list, get, add, update and delete; `SQLProductRepository` implements these operations with parameterized SQL. `app/main.py`: routes take the repository via dependency injection and invoke it, instead of embedding SQL in controllers. This improves separation of concerns, testability and maintainability. Changing database access is localized to the repository; the pattern adds abstraction and does not eliminate the need to account for database differences.

## Optional local functional tests

These exercise the API against a temporary SQLite database; they do not certify Docker or PostgreSQL execution.

```cmd
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements-test.txt
python -m unittest discover -s tests -v
```

## Architecture

Browser at `localhost:8000` -> host port 8000 -> web container TCP 8000 -> Compose network (`db:5432`) -> PostgreSQL -> named volume `stocktrack_data` (Compose prefixes its actual volume name with project name). The database is not published to the host. The web image runs as a non-root Linux user. A health check ensures the database is ready before the web service starts.

## GitHub

Create an empty repository named `IT120-StockTrack` (without generated README or license). Then run:

```cmd
git init
git add .
git status
git check-ignore .env
git commit -m "Initial StockTrack Docker project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/IT120-StockTrack.git
git push -u origin main
```

Replace YOUR_USERNAME with your GitHub username. Confirm `.env` is ignored and absent from GitHub. Make the repository accessible to the instructor. The instructor requires PDF documentation with actual screenshots, and the YouTube video link (Public or Unlisted). See `docs/DEMO_AND_EVIDENCE.md`.

## Scope and limitations

This is a local classroom demonstration, without multi-user login, stock movement auditing or production hardening. The database connection is configured through environment variables. Deploy only to your own computer for the demonstration; production would require authentication, authorization, HTTPS, backups and operational monitoring.
