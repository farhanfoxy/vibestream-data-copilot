from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from typing import Any

import pyodbc

from app.config import get_settings


@contextmanager
def database_connection() -> Iterator[pyodbc.Connection]:
    settings = get_settings()

    connection = pyodbc.connect(
        settings.odbc_connection_string,
        autocommit=True,
        timeout=5,
    )

    try:
        yield connection
    finally:
        connection.close()


def fetch_all(
    query: str,
    parameters: Sequence[Any] = (),
) -> list[dict[str, Any]]:
    with database_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(query, *parameters)

        columns = [column[0] for column in cursor.description]

        return [
            dict(zip(columns, row, strict=True))
            for row in cursor.fetchall()
        ]