from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


def _odbc_value(value: str) -> str:
    return "{" + value.replace("}", "}}") + "}"


class Settings(BaseSettings):
    db_server: str
    db_database: str = "VibeStreamDB"
    db_driver: str = "ODBC Driver 18 for SQL Server"
    db_username: str
    db_password: SecretStr
    db_encrypt: bool = True
    db_trust_server_certificate: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def odbc_connection_string(self) -> str:
        encrypt = "yes" if self.db_encrypt else "no"
        trust_certificate = (
            "yes" if self.db_trust_server_certificate else "no"
        )

        return (
            f"DRIVER={_odbc_value(self.db_driver)};"
            f"SERVER={_odbc_value(self.db_server)};"
            f"DATABASE={_odbc_value(self.db_database)};"
            f"UID={_odbc_value(self.db_username)};"
            f"PWD={_odbc_value(self.db_password.get_secret_value())};"
            f"Encrypt={encrypt};"
            f"TrustServerCertificate={trust_certificate};"
            "ApplicationIntent=ReadOnly;"
            "APP={VibeStream Data Copilot API};"
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()