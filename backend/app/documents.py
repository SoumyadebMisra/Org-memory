from typing import Annotated
from uuid import UUID, uuid4

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, ConfigDict, StringConstraints

from app.access import Admin, Member

router = APIRouter(prefix="/companies/{company_id}/documents", tags=["documents"])


class DocumentInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=1, max_length=200, pattern=r"^[^\x00]*$"),
    ]
    content: Annotated[str, StringConstraints(min_length=1, max_length=250_000, pattern=r"^[^\x00]*$")]


class DocumentSummary(BaseModel):
    id: UUID
    title: str


class Document(DocumentSummary):
    content: str


@router.post("", status_code=201)
def create_document(document: DocumentInput, access: Admin) -> Document:
    document_id = uuid4()
    access.db.execute(
        "INSERT INTO company_documents (company_id, id, title, content) VALUES (%s, %s, %s, %s)",
        (access.company_id, document_id, document.title, document.content),
    )
    return Document(id=document_id, **document.model_dump())


@router.get("")
def list_documents(
    access: Member,
    limit: Annotated[int, Query(ge=1, le=100)] = 50,
    after: UUID | None = None,
) -> list[DocumentSummary]:
    rows = access.db.execute(
        """
        SELECT id, title FROM company_documents
        WHERE company_id = %s AND (%s::uuid IS NULL OR id > %s)
        ORDER BY id LIMIT %s
        """,
        (access.company_id, after, after, limit),
    ).fetchall()
    return [DocumentSummary.model_validate(row) for row in rows]


@router.get("/{document_id}")
def read_document(document_id: UUID, access: Member) -> Document:
    row = access.db.execute(
        "SELECT id, title, content FROM company_documents WHERE company_id = %s AND id = %s",
        (access.company_id, document_id),
    ).fetchone()
    if row is None:
        raise HTTPException(404, "Document not found")
    return Document.model_validate(row)


@router.put("/{document_id}")
def replace_document(document_id: UUID, document: DocumentInput, access: Admin) -> Document:
    row = access.db.execute(
        """
        UPDATE company_documents SET title = %s, content = %s
        WHERE company_id = %s AND id = %s
        RETURNING id, title, content
        """,
        (document.title, document.content, access.company_id, document_id),
    ).fetchone()
    if row is None:
        raise HTTPException(404, "Document not found")
    return Document.model_validate(row)
