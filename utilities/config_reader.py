"""Reads framework settings from config/config.ini (env vars can override DB settings)."""
import configparser
import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
_parser = configparser.ConfigParser()
_parser.read(ROOT_DIR / "config" / "config.ini")


class ConfigReader:
    @staticmethod
    def base_url() -> str:
        return os.getenv("ORANGEHRM_URL", _parser.get("app", "base_url")).rstrip("/")

    @staticmethod
    def admin_credentials() -> tuple[str, str]:
        return _parser.get("app", "admin_username"), _parser.get("app", "admin_password")

    @staticmethod
    def browser() -> str:
        return _parser.get("browser", "name", fallback="chrome")

    @staticmethod
    def headless() -> bool:
        return _parser.getboolean("browser", "headless", fallback=False)

    @staticmethod
    def explicit_wait() -> int:
        return _parser.getint("browser", "explicit_wait", fallback=20)

    @staticmethod
    def page_load_timeout() -> int:
        return _parser.getint("browser", "page_load_timeout", fallback=60)

    @staticmethod
    def db_enabled() -> bool:
        return os.getenv("DB_ENABLED", _parser.get("database", "enabled")).lower() == "true"

    @staticmethod
    def db_settings() -> dict:
        section = _parser["database"]
        return {
            "host": os.getenv("DB_HOST", section.get("host")),
            "port": int(os.getenv("DB_PORT", section.get("port"))),
            "user": os.getenv("DB_USER", section.get("user")),
            "password": os.getenv("DB_PASSWORD", section.get("password")),
            "database": os.getenv("DB_NAME", section.get("name")),
        }
