import os

from psycopg import Connection, connect
from psycopg.rows import DictRow, dict_row


def open_database() -> Connection[DictRow]:
    dsn = os.environ.get("ORGMEMORY_DATABASE_URL")
    if not dsn:
        raise RuntimeError("Set ORGMEMORY_DATABASE_URL to a PostgreSQL connection string.")
    return connect(dsn, row_factory=dict_row, connect_timeout=5)
