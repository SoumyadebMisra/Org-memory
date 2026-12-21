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

## Project documents

- [Product requirements](docs/PRODUCT_REQUIREMENTS.md)
- [Architecture and design trade-offs](docs/ARCHITECTURE.md)
- [Ontology and time semantics](docs/ONTOLOGY.md)
- [Security requirements](docs/SECURITY.md)
- [Twelve-week roadmap](docs/ROADMAP.md)
- [Progress checklist](docs/PROGRESS.md)
