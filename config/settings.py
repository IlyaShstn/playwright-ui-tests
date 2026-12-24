from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    base_url: str = "https://www.aena.es"
    airport_path: str = "/en/alicante-elche.html"
    headless: bool = True
    default_timeout_ms: int = 15_000


settings = Settings()
