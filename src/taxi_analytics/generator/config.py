from dataclasses import dataclass
from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class ClickHouseSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="CLICKHOUSE_",
        case_sensitive=False,
        extra="ignore",
    )

    host: str = Field(default="localhost", description="ClickHouse server host")
    port: int = Field(default=9000, ge=1, le=65535, description="ClickHouse server port")
    user: str = Field(default="default", description="ClickHouse username")
    password: str = Field(default="", description="ClickHouse password")
    database: str = Field(default="default", description="ClickHouse database name")


class GeneratorSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="GENERATOR_",
        case_sensitive=False,
        extra="ignore",
    )

    interval_seconds: int = Field(default=1, ge=0)
    seed: int = Field(default=42, ge=0, description="Random seed for reproducibility")
    batch_size: int = Field(default=1000, ge=1, description="Number of records in one batch")
    anomaly_probability: float = Field(default=0.02, ge=0.0, le=1.0)
    anomaly_strength: float = Field(default=3.0, ge=0.0)
    log_level: str = Field(default="INFO")
    retry_max_attempts: int = Field(default=3, ge=0)
    retry_base_delay: float = Field(default=1.0, ge=0.0)
    retry_max_delay: float = Field(default=30.0, ge=0.0)
    retry_backoff_factor: float = Field(default=2.0, ge=1.0)


@dataclass(frozen=True, slots=True)
class Settings:
    clickhouse: ClickHouseSettings
    generator: GeneratorSettings


@lru_cache
def get_settings() -> Settings:
    return Settings(
        clickhouse=ClickHouseSettings(),
        generator=GeneratorSettings(),
    )