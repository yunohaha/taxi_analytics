from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from dataclasses import dataclass
from functools import lru_cache

class ClickHouseSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        env_prefix="CLICKHOUSE_",
        case_sensitive=False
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
        case_sensitive=False
        )
    interval_seconds: int = Field(default=1.0, ge=0.0)
    seed: int = Field(default=42, ge=0, description="Random seed for reproducibility")  
    batch_size: int = Field(default=1000, ge=1, description="Number of records to generate in one batch")    
    anomaly_probability: float = Field(default=0.02, ge=0.0, le=1.0, description="Probability of generating an anomalous record")
    anomaly_strength: float = Field(default=3.0, ge=0.0, description="Strength of the anomaly, higher values result in more extreme anomalies")
    log_level: str = Field(default="INFO", description="Logging level for the generator")   
    retry_max_attempts: int = Field(default=3, ge=0, description="Maximum number of retry attempts for failed operations")  
    retry_base_delay: float = Field(default=1.0, ge=0.0, description="Base delay in seconds for retry attempts, will be multiplied by the attempt number")  
    retry_max_delay: float = Field(default=30.0, ge=0.0, description="Maximum delay in seconds for retry attempts") 
    retry_backoff_factor: float = Field(default=2.0, ge=1.0, description="Backoff factor for retry attempts, controls how the delay increases with each attempt")   

@dataclass(frozen=True, slots=True)
class Settings(BaseSettings):
    clickhouse: ClickHouseSettings 
    generator: GeneratorSettings 

@lru_cache
def get_settings() -> Settings:
    return Settings(
        clickhouse=ClickHouseSettings(),
        generator=GeneratorSettings()
    )