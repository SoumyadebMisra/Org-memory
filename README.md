# OrgMemory

OrgMemory is an evidence-backed engineering memory for teams. The first release helps engineers find what their team decided, why, and which GitHub records support the answer.

The foundation provides a local PostgreSQL/pgvector, Neo4j, and Redis stack, a FastAPI liveness endpoint, and a Next.js landing page. All examples use invented data.

## Local development

Prerequisites are Docker with Compose v2, Python 3.12+, uv, and Node.js 22 with npm.

From the repository root:

```sh
cp .env.example .env
docker compose config --quiet
docker compose up -d --wait
```

Run the API and frontend in separate terminals from the repository root:

```sh
cd backend
uv run --locked uvicorn app.main:app --host 127.0.0.1 --port 8000
```

```sh
cd frontend
npm ci
npm run dev
```

Open [the frontend](http://127.0.0.1:3000) and check [API liveness](http://127.0.0.1:8000/health), which returns `{"status":"ok"}`. The apps can also start without the database services. The pgvector image supplies the extension files. A future migration will enable the extension in the application database.

Run `docker compose down` to stop the services and retain database volumes. Use the sample credentials exclusively for local development.

## Codex Cloud development

Create a private Codex Cloud environment named `OrgMemory` and select `SoumyadebMisra/Org-memory`. During setup, use Python 3.12 or newer, uv, and Node.js 22 or newer with npm. Enable package manager access for PyPI and npm. Use the following install command from the repository root. [Codex Cloud environment setup](https://learn.chatgpt.com/docs/environments/cloud-environments)

```sh
bash scripts/codex-cloud-setup.sh
```

Verify the frontend with `npm --prefix frontend run build -- --webpack` and `npm --prefix frontend run typecheck`. Run the following commands in separate terminals from the repository root to start the API and frontend.

```sh
cd backend
uv run --locked uvicorn app.main:app --host 127.0.0.1 --port 8002
```

```sh
cd frontend
npm exec --offline -- next dev --webpack --hostname 0.0.0.0 --port 3000
```

Check API liveness with `curl -fsS http://127.0.0.1:8002/health` from the Cloud task. Add port `3000` to HTTP Previews to open the frontend from your phone. The Week 1 apps run without Compose services, environment variables, or secrets.

After setup succeeds, publish the private environment. In the ChatGPT mobile app, open Codex and select `OrgMemory` to start a task.

## Company API

Start PostgreSQL with `docker compose up -d --wait postgres` after setting up the local `.env` file. Set `ORGMEMORY_DATABASE_URL` in the API and operator shells to a PostgreSQL connection string. The following example uses the sample local credentials and assumes the API runs on the Cloud development port.

```sh
cd backend
export ORGMEMORY_DATABASE_URL=postgresql://orgmemory:orgmemory-local@127.0.0.1:5432/orgmemory
uv run --locked python -m app.manage migrate
company_id=$(uv run --locked python -m app.manage create-company "Example company")
user_id=$(uv run --locked python -c 'from uuid import uuid4; print(uuid4())')
token=$(uv run --locked python -m app.manage grant "$company_id" "$user_id" admin)
curl -fsS -X POST "http://127.0.0.1:8002/companies/$company_id/documents" \
  -H "Authorization: Bearer $token" -H 'Content-Type: application/json' \
  -d '{"title":"Release plan","content":"Synthetic draft"}'
```

Use `grant COMPANY_ID USER_ID employee` to provision read-only access for another user. Credentials expire after 30 days. Running `grant` again for the same membership changes its role and replaces its credential. `revoke COMPANY_ID USER_ID` removes that membership. These are operator commands. Keep issued credentials private and use HTTPS when sending them outside the local machine.

| Route under `/companies/{company_id}` | Admin | Employee |
| --- | --- | --- |
| `POST /documents` with JSON `title` and `content` | Create | |
| `GET /documents` | List | List |
| `GET /documents/{document_id}` | Read | Read |
| `PUT /documents/{document_id}` with JSON `title` and `content` | Replace | |
| `GET /graph` | Read | Read |
| `PUT /graph` with JSON `nodes` and `edges` | Replace | |

The document list returns IDs and titles. Pass `limit` and the last returned ID as `after` to page through it. Document content is stored as submitted text. The manually maintained graph starts empty. Nodes have a UUID `id` and a `label`. Edges have `source` and `target` node UUIDs and a `label`. Document ingestion and graph projection are future work.

From `backend`, set `ORGMEMORY_TEST_DATABASE_URL` to a dedicated PostgreSQL test database and run `uv run --locked python -m pytest -q` to exercise the company permission checks.

## Project documents

- [Product requirements](docs/PRODUCT_REQUIREMENTS.md)
- [Architecture and design trade-offs](docs/ARCHITECTURE.md)
- [Ontology and time semantics](docs/ONTOLOGY.md)
- [Security requirements](docs/SECURITY.md)
- [Twelve-week roadmap](docs/ROADMAP.md)
- [Progress checklist](docs/PROGRESS.md)
