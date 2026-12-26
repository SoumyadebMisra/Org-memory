"""Operator commands for schema setup and company credential provisioning."""

import argparse
import secrets
from pathlib import Path
from uuid import UUID, uuid4

from app.access import Role, token_digest
from app.db import open_database

MIGRATION = Path(__file__).resolve().parents[1] / "migrations" / "001_company_access.sql"


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m app.manage")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("migrate", help="Apply the initial company schema")
    company = commands.add_parser("create-company")
    company.add_argument("name")
    grant = commands.add_parser("grant", help="Set membership role and issue a new 30-day credential")
    revoke = commands.add_parser("revoke", help="Remove membership and invalidate its credential")
    for command in (grant, revoke):
        command.add_argument("company_id", type=UUID)
        command.add_argument("user_id", type=UUID)
    grant.add_argument("role", choices=[role.value for role in Role])
    args = parser.parse_args()
    output: str | None = None

    with open_database() as db:
        match args.command:
            case "migrate":
                db.execute("SELECT pg_advisory_xact_lock(hashtext('orgmemory-schema'))")
                db.execute(MIGRATION.read_text(encoding="utf-8"))
            case "create-company":
                company_id = uuid4()
                db.execute(
                    "INSERT INTO companies (id, name) VALUES (%s, %s)",
                    (company_id, args.name),
                )
                output = str(company_id)
            case "grant":
                token = secrets.token_urlsafe(32)
                db.execute(
                    """
                    INSERT INTO company_memberships (company_id, user_id, role, token_digest, expires_at)
                    VALUES (%s, %s, %s, %s, clock_timestamp() + interval '30 days')
                    ON CONFLICT (company_id, user_id) DO UPDATE
                    SET role = excluded.role, token_digest = excluded.token_digest, expires_at = excluded.expires_at
                    """,
                    (args.company_id, args.user_id, args.role, token_digest(token)),
                )
                output = token
            case "revoke":
                db.execute(
                    "DELETE FROM company_memberships WHERE company_id = %s AND user_id = %s",
                    (args.company_id, args.user_id),
                )

    if output is not None:
        print(output)


if __name__ == "__main__":
    main()
