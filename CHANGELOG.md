# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

---

## [1.2.2] — 2026-12-30

### 🔒 Security
- **No code runs while dependencies install**: Generated `requirements.txt` files now include `--only-binary :all:`, so pip refuses source packages, whose build scripts can run anything on your machine. `uv` ignores that line, so pass it `--no-build`. This covers the automatic install, Docker builds and your own `pip install -r requirements.txt`.
- **Brand-new releases are skipped**: The automatic install and the Docker build ignore releases less than 7 days old, the window in which hijacked packages are usually caught. This needs a recent pip, so the CLI upgrades pip inside the new virtual environment first and tells you if the check isn't available.

- **Secret key no longer committed**: The generated `SECRET_KEY` was written to `.env.example`, a file meant for version control. It now goes only in `.env`, which git ignores, and `.env.example` has instructions for making one instead. You no longer need to run `cp .env.example .env`.

> **Projects made with 1.2.1 or earlier:** if you copied `.env.example` to `.env` and committed `.env.example`, your key is in your git history. Set a new `SECRET_KEY` in `.env` and blank the one in `.env.example`. Existing logins will be signed out.

### ⚠️ Known limits
- Python 3.8 on Apple Silicon and Alpine Linux needs a source build of `backports.zoneinfo`, so the install stops there. Use Python 3.9 or newer.

---

## [1.2.1] — 2026-12-30

### 🐛 Bug Fixes
- **Python 3.8 and 3.9 startup crash**: `django-kickstart` 1.2.0 failed on import with `TypeError: unsupported operand type(s) for |` on Python 3.8 and 3.9. Both versions work again.

### ✨ Features
- **Automatic PostgreSQL database**: Local `--db postgresql` projects now create the `<project>_db` database when `psql` is on your PATH and the default local credentials work. If not, the project is still generated and the CLI prints the command to run by hand.

---

## [1.2.0] — 2026-11-18

### ✨ Features & UI Redesign
- **Hallmark `Cobalt` MVP Starter UI**: Redesigned `base.html`, `home.html`, `about.html`, and `style.css` using the Hallmark `Cobalt` (`modern-minimal`) design system — featuring a full OKLCH token sheet (`static/css/tokens.css`), `Space Grotesk` + `IBM Plex Sans` + `JetBrains Mono` typography, an asymmetric split diptych hero with live runtime spec readout, a working `⌘K` / `Ctrl+K` route command palette, tabular item registry, and a dark graphite terminal quickstart band.
- **Custom `--app` CLI Flag**: Added `--app` option to `django-kickstart create` to customize the starter Django app name (defaults to `core`) with automatic PascalCase `AppConfig` generation.
- **Ready-to-Run Initial Migration**: Generated apps now include `<app>/migrations/0001_initial.py` for the `Item` model so `python manage.py migrate` and `python manage.py test` work immediately out of the box.
- **`django-filter` Pre-configured**: Added `django_filters` to `INSTALLED_APPS`, `REST_FRAMEWORK["DEFAULT_FILTER_BACKENDS"]`, and `ItemViewSet.filterset_fields` for API projects.
- **FBV API `PATCH` Support**: Added `PATCH` partial-update support and `is_active=True` detail filtering to Function-Based API views for full parity with Class-Based `ModelViewSet`.

### 🐛 Bug Fixes & Security
- **Docker + PostgreSQL Credentials Alignment**: Aligned `docker-compose.yml` database service credentials with `.env` (`DB_NAME`, `DB_USER`, `DB_PASSWORD`) so `docker compose up --build` connects cleanly out of the box.
- **Windows CRLF & Bind-Mount Entrypoint Fix**: Forced LF (`\n`) line endings on all generated files and installed `entrypoint.sh` to `/usr/local/bin/entrypoint.sh` inside the Docker image so host volume mounts never overwrite container entrypoint permissions or line endings.
- **SQLite Docker Migrations**: Included `entrypoint.sh` for all `--docker` builds so SQLite containers also apply migrations automatically on startup.
- **Env-Safe `SECRET_KEY` Generation**: Excluded `#`, `$`, quotes, and backslashes from generated `SECRET_KEY` values to prevent `python-decouple` inline-comment truncation and Docker Compose variable interpolation errors.
- **Strict Identifier & Collision Validation**: Added validation rejecting Python keywords (`class`, `def`, `async`), reserved package names (`django`, `test`, `site`), and `project_name == app_name` collisions.

---

## [1.1.0] — 2026-02-20

### 🐛 Bug Fixes

- **Fix `TemplateNotFound: .env.example.j2` on project creation**: Dotfile templates (`.env.example.j2`, `.gitignore.j2`, `.dockerignore.j2`) were silently excluded from the published wheel because setuptools' glob `**/*.j2` does not match leading-dot filenames. All three are now listed explicitly in `[tool.setuptools.package-data]`, resolving the crash for all project types including `--docker`.

---

## [1.0.6] — 2026-02-20

### 🐛 Bug Fixes

- **Fix missing dotfile templates in published package**: `.env.example.j2`, `.gitignore.j2`, and `.dockerignore.j2` were excluded from the wheel because Python's glob `*` does not match leading-dot filenames. These three templates are now listed explicitly in `[tool.setuptools.package-data]`, so `django-kickstart create --docker` (and all other project types) no longer raises `jinja2.exceptions.TemplateNotFound`.

---

## [1.0.5] — 2026-02-20

### 🐳 Docker Support

- **New `--docker` flag**: Adds a ready-to-use Docker setup to any generated project
- **`Dockerfile`**: Multi-stage-friendly, based on `python:3.12-slim-bookworm` (Debian Buster EOL replaced); uses `--no-cache-dir` and a single chained `RUN` to minimise image layers and size
- **`docker-compose.yml`**: PostgreSQL projects get a full `web` + `db` service setup; SQLite projects get a minimal single-service config; deprecated `version:` field removed
- **`entrypoint.sh`**: Generated for PostgreSQL projects only — waits for the database to be ready via `nc` before running migrations; `set -e` ensures the container exits on any failure
- **`.dockerignore`**: Excludes `venv`, `__pycache__`, `.env`, `*.sqlite3`, `staticfiles/`, `media/`, and other build-irrelevant paths
- **Health-checked `depends_on`**: Compose uses `condition: service_healthy` with a `pg_isready` healthcheck on the `db` service — container startup order is now truly safe
- **Correct Docker DB host**: `DB_HOST` is injected as `db` (the Compose service name) via the `environment` block, overriding any `.env` value that would incorrectly point to `localhost`
- **Context-aware next steps**: When `--docker` is used, the post-generation output shows `docker-compose up --build` and `docker-compose exec web python manage.py createsuperuser` instead of local-dev instructions

## [1.0.2] — 2026-02-18

### 🚀 Features

- **Auto virtual environment**: `django-kickstart create` now automatically creates a venv and installs dependencies
- **Cross-platform support**: Improved Windows/Unix compatibility for venv creation

## [1.0.0] — 2026-02-18

### 🚀 Features
- **Project type choice**: Generate MVP (traditional Django with templates) or API (Django REST Framework) projects
- **View style choice**: Function-Based Views (FBV) or Class-Based Views (CBV)
- **Database choice**: SQLite (development) or PostgreSQL (production)
- Interactive CLI with colorful prompts and one-liner flag mode
- Production-ready `settings.py` with environment variable support via `python-decouple`
- Admin panel enabled and configured out of the box
- URL routing fully wired (admin + app)
- Example `Item` model with admin registration, tests, and views
- DRF browsable API with pagination and permissions (API projects)
- CORS support via `django-cors-headers` (API projects)
- Modern starter HTML templates and CSS (MVP projects)
- `ModelForm` with widget customization (MVP projects)
- `.env.example` and `.gitignore` auto-generated

### 🔒 Security
- **Auto-generated SECRET_KEY**: Each project gets a unique 50-character cryptographically random key — no shared insecure defaults
- **Mandatory SECRET_KEY**: App fails immediately if `SECRET_KEY` is not set in environment, preventing silent insecure operation
- **Path traversal protection**: All generated file paths are validated to stay within the project directory
- **Overwrite protection**: CLI refuses to overwrite existing project directories, preventing accidental data loss
- **Input validation**: Project names are validated against a strict `[a-zA-Z_][a-zA-Z0-9_]*` pattern in both CLI and generator
- **API permissions**: All FBV API views include `@permission_classes([IsAuthenticatedOrReadOnly])` — matching CBV security
- **`.env` in `.gitignore`**: Secrets are excluded from version control by default, while `.env.example` is preserved
- Production security settings (HSTS, secure cookies, XSS protection) included as ready-to-uncomment block
- All 4 Django password validators enabled by default
