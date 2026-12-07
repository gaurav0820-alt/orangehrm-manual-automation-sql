"""Small PyMySQL wrapper for running validation queries against OrangeHRM's database."""
import pymysql
from pymysql.cursors import DictCursor

from utilities.config_reader import ConfigReader
from utilities.logger import get_logger


class DBClient:
    def __init__(self):
        self.log = get_logger("DB")
        self.connection = pymysql.connect(**ConfigReader.db_settings(), cursorclass=DictCursor,
                                          autocommit=True, connect_timeout=10)

    def fetch_all(self, query: str, params: tuple = ()) -> list[dict]:
        with self.connection.cursor() as cursor:
            cursor.execute(query, params)
            rows = cursor.fetchall()
        self.log.info("Query returned %d row(s): %s", len(rows), " ".join(query.split())[:120])
        return list(rows)

    def fetch_one(self, query: str, params: tuple = ()) -> dict | None:
        rows = self.fetch_all(query, params)
        return rows[0] if rows else None

    def close(self):
        self.connection.close()
