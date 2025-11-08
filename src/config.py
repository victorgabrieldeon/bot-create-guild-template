from pydantic_settings import BaseSettings


__all__ = ("config",)


class _Config(BaseSettings):
    model_config = {
        "env_file": ".env",
        "extra": "ignore",
    }

    BOT_TOKEN: str
    GOOGLE_API_KEY: str


config = _Config(_env_file=".env")  # type: ignore
