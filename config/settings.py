from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    base_url: str = "https://www.saucedemo.com"
    headless: bool = True
    default_timeout_ms: int = 10_000


settings = Settings()
