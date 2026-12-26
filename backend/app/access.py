import re
from collections.abc import Iterator
from dataclasses import dataclass
from enum import StrEnum
from hashlib import sha256
from typing import Annotated
from uuid import UUID

from fastapi import Depends, HTTPException, Response
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from psycopg import Connection, OperationalError
from psycopg.rows import DictRow

from app.db import open_database

bearer = HTTPBearer(auto_error=False)


class Role(StrEnum):
    ADMIN = "admin"
    EMPLOYEE = "employee"


@dataclass(frozen=True)
class CompanyAccess:
    company_id: UUID
    role: Role
    db: Connection[DictRow]


def token_digest(token: str) -> bytes:
    return sha256(token.encode("ascii")).digest()


def company_member(
    company_id: UUID,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)],
    response: Response,
) -> Iterator[CompanyAccess]:
    if credentials is None or not re.fullmatch(r"[A-Za-z0-9_-]{43}", credentials.credentials):
        raise _unauthenticated()

    try:
        connection = open_database()
    except (RuntimeError, OperationalError):
        raise HTTPException(503, "Company storage unavailable") from None

    with connection as db:
        membership = db.execute(
            """
            SELECT company_id, role FROM company_memberships
            WHERE token_digest = %s AND expires_at > clock_timestamp()
            FOR SHARE
            """,
            (token_digest(credentials.credentials),),
        ).fetchone()
        if membership is None:
            raise _unauthenticated()
        if membership["company_id"] != company_id:
            raise HTTPException(403, "Company access denied")

        response.headers["Cache-Control"] = "no-store"
        yield CompanyAccess(membership["company_id"], Role(membership["role"]), db)


def _unauthenticated() -> HTTPException:
    return HTTPException(401, "Valid bearer credential required", headers={"WWW-Authenticate": "Bearer"})


Member = Annotated[CompanyAccess, Depends(company_member, scope="function")]


def company_admin(access: Member) -> CompanyAccess:
    if access.role != Role.ADMIN:
        raise HTTPException(403, "Company admin role required")
    return access


Admin = Annotated[CompanyAccess, Depends(company_admin)]
