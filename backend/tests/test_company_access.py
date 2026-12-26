import os
import subprocess
import sys
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from app.db import open_database
from app.main import app


def manage(*args: str) -> str:
    return subprocess.check_output([sys.executable, "-m", "app.manage", *args], text=True).strip()


def bearer(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def companies(monkeypatch):
    dsn = os.environ.get("ORGMEMORY_TEST_DATABASE_URL")
    if not dsn:
        pytest.skip("Set ORGMEMORY_TEST_DATABASE_URL to a test PostgreSQL database")
    monkeypatch.setenv("ORGMEMORY_DATABASE_URL", dsn)
    manage("migrate")
    ids = [manage("create-company", f"Synthetic company {uuid4()}") for _ in range(2)]
    try:
        yield ids
    finally:
        with open_database() as db:
            for company_id in ids:
                db.execute("DELETE FROM company_documents WHERE company_id = %s", (company_id,))
                db.execute("DELETE FROM company_graphs WHERE company_id = %s", (company_id,))
                db.execute("DELETE FROM company_memberships WHERE company_id = %s", (company_id,))
                db.execute("DELETE FROM companies WHERE id = %s", (company_id,))


def test_credentials_are_scoped_and_revocable(companies):
    company, other = companies
    user = str(uuid4())
    admin = bearer(manage("grant", company, user, "admin"))
    employee = bearer(manage("grant", other, user, "employee"))
    with TestClient(app) as client:
        docs = f"/companies/{company}/documents"
        assert client.get(docs).status_code == 401
        assert client.get(docs, headers=bearer("a" * 43)).status_code == 401
        assert client.get(docs, headers=employee).status_code == 403

        replacement = bearer(manage("grant", company, user, "employee"))
        assert client.get(docs, headers=admin).status_code == 401
        assert client.post(docs, headers=replacement, json={"title": "Plan", "content": "Draft"}).status_code == 403

        with open_database() as db:
            db.execute(
                "UPDATE company_memberships SET expires_at = now() WHERE company_id = %s AND user_id = %s",
                (company, user),
            )
        assert client.get(docs, headers=replacement).status_code == 401
        replacement = bearer(manage("grant", company, user, "employee"))
        manage("revoke", company, user)
        assert client.get(docs, headers=replacement).status_code == 401


def test_document_reads_and_writes_enforce_company_roles(companies):
    company, other = companies
    admin = bearer(manage("grant", company, str(uuid4()), "admin"))
    employee = bearer(manage("grant", company, str(uuid4()), "employee"))
    other_admin = bearer(manage("grant", other, str(uuid4()), "admin"))
    docs = f"/companies/{company}/documents"
    payload = {"title": "Release plan", "content": "Synthetic draft\nSecond line"}
    with TestClient(app) as client:
        response = client.post(docs, headers=admin, json=payload)
        assert response.status_code == 201, response.text
        document = response.json()
        document_id = document["id"]
        detail = f"{docs}/{document_id}"
        assert client.get(detail, headers=employee).json() == document
        assert client.get(docs, headers=employee).json() == [{"id": document_id, "title": payload["title"]}]
        assert client.get(docs, headers=employee, params={"after": document_id}).json() == []
        assert client.put(detail, headers=employee, json=payload).status_code == 403
        edited = {**payload, "content": "Synthetic final"}
        assert client.put(detail, headers=admin, json=edited).status_code == 200
        assert client.get(detail, headers=employee).json() == {"id": document_id, **edited}

        other_docs = f"/companies/{other}/documents"
        assert client.get(other_docs, headers=other_admin).json() == []
        assert client.get(f"{other_docs}/{document_id}", headers=other_admin).status_code == 404
        assert client.put(f"{other_docs}/{document_id}", headers=other_admin, json=edited).status_code == 404


def test_graph_is_company_scoped_and_only_admin_can_replace_it(companies):
    company, other = companies
    admin = bearer(manage("grant", company, str(uuid4()), "admin"))
    employee = bearer(manage("grant", company, str(uuid4()), "employee"))
    other_admin = bearer(manage("grant", other, str(uuid4()), "admin"))
    graph = f"/companies/{company}/graph"
    empty = {"nodes": [], "edges": []}
    a, b = str(uuid4()), str(uuid4())
    edge = {"source": a, "target": b, "label": "depends on"}
    payload = {"nodes": [{"id": a, "label": "UI"}, {"id": b, "label": "API"}], "edges": [edge]}
    with TestClient(app) as client:
        assert client.get(graph, headers=employee).json() == empty
        assert client.put(graph, headers=employee, json=payload).status_code == 403
        assert client.put(graph, headers=admin, json={**empty, "edges": [edge]}).status_code == 422
        response = client.put(graph, headers=admin, json=payload)
        assert response.status_code == 200, response.text
        assert client.get(graph, headers=employee).json() == payload
        assert client.get(graph, headers=other_admin).status_code == 403
        assert client.get(f"/companies/{other}/graph", headers=other_admin).json() == empty
