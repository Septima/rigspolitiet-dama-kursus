"""Demonstration af en simpel logging-handler til SQL Server."""

import logging
import os
import sys
from contextlib import closing
from datetime import datetime, timezone

import pyodbc


class SqlServerHandler(logging.Handler):
    def __init__(self, connection_string: str):
        super().__init__()
        self.connection_string = connection_string

    def emit(self, record: logging.LogRecord):
        tidspunkt = datetime.fromtimestamp(record.created, timezone.utc).replace(tzinfo=None)
        with closing(pyodbc.connect(self.connection_string)) as forbindelse:
            forbindelse.cursor().execute(
                "INSERT INTO dbo.kursus_log (tidspunkt_utc, niveau, besked) VALUES (?, ?, ?)",
                tidspunkt,
                record.levelname,
                record.getMessage(),
            )
            forbindelse.commit()


def main():
    connection_string = os.environ.get("DAG1_LOG_DATABASE")
    if not connection_string:
        raise RuntimeError("Miljøvariablen DAG1_LOG_DATABASE skal være sat")

    logger = logging.getLogger("kursus.database")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    terminal = logging.StreamHandler(sys.stdout)
    terminal.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
    logger.addHandler(terminal)
    database = SqlServerHandler(connection_string)
    logger.addHandler(database)

    try:
        logger.info("Jobbet starter")
        logger.warning("En række overholder ikke kvalitetsreglerne")
    finally:
        logger.removeHandler(database)
        database.close()


if __name__ == "__main__":
    main()
