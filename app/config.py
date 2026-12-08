"""Settings come from environment variables (12-factor app, factor III)."""

import os
import secrets
from collections.abc import Mapping
from dataclasses import dataclass

DEV_ONLY_SECRET = "dev-only-secret-change-me-before-production"
_MIN_PRODUCTION_SECRET_LENGTH = 32


@dataclass(frozen=True)
class Settings:
    env: str = "dev"
    secret_key: str = DEV_ONLY_SECRET
    database_path: str = "var/policydesk.db"
    llm_provider: str = "offline"
    embedding_provider: str = "offline"
    llm_api_key: str = ""
    llm_api_url: str = ""
    llm_model: str = "gemini-3.5-flash-lite"
    embedding_model: str = "gemini-embedding-2"
    price_input_per_million: float = 0.30
    price_output_per_million: float = 2.50
    monthly_token_budget: int = 2_000_000
    rate_limit_per_minute: int = 30
    login_limit_per_minute: int = 10
    session_minutes: int = 30
    max_question_chars: int = 500
    max_body_bytes: int = 64_000
    cache_ttl_seconds: int = 300
    offline_delay_ms: int = 0
    metrics_token: str = ""

    @property
    def is_prod(self) -> bool:
        return self.env.lower() in {"prod", "production"}


def _int_setting(environ: Mapping[str, str], name: str, default: int) -> int:
    try:
        return int(environ.get(name, "").strip() or str(default))
    except ValueError as error:
        raise RuntimeError(f"{name} must be an integer") from error


def _float_setting(environ: Mapping[str, str], name: str, default: float) -> float:
    try:
        return float(environ.get(name, "").strip() or str(default))
    except ValueError as error:
        raise RuntimeError(f"{name} must be a number") from error


def load_settings(environ: Mapping[str, str] | None = None) -> Settings:
    """Build validated settings from the process environment or a supplied mapping."""
    source = os.environ if environ is None else environ

    def text(name: str, default: str) -> str:
        return source.get(name, "").strip() or default

    def integer(name: str, default: int) -> int:
        return _int_setting(source, name, default)

    def number(name: str, default: float) -> float:
        return _float_setting(source, name, default)

    app_env = text("APP_ENV", "dev")
    is_prod = app_env.lower() in {"prod", "production"}
    configured_secret = source.get("SECRET_KEY", "").strip()

    if is_prod and (
        not configured_secret
        or len(configured_secret.strip()) < _MIN_PRODUCTION_SECRET_LENGTH
        or configured_secret == DEV_ONLY_SECRET
    ):
        raise RuntimeError("SECRET_KEY must be a random value of 32+ characters")

    secret_key = configured_secret or secrets.token_urlsafe(48)
    llm_provider = text("LLM_PROVIDER", "offline")
    embedding_provider = text("EMBEDDING_PROVIDER", "offline")
    llm_api_key = text("LLM_API_KEY", "")
    llm_api_url = text("LLM_API_URL", "")
    if llm_provider != "offline" and not llm_api_key:
        raise RuntimeError("LLM_API_KEY is needed when LLM_PROVIDER is not 'offline'")
    if llm_provider == "openai" and not llm_api_url:
        raise RuntimeError("LLM_API_URL is needed when LLM_PROVIDER is 'openai'")
    if embedding_provider == "gemini" and not llm_api_key:
        raise RuntimeError("LLM_API_KEY must hold your Gemini key for embeddings")

    return Settings(
        env=app_env,
        secret_key=secret_key,
        database_path=text("DATABASE_PATH", "var/policydesk.db"),
        llm_provider=llm_provider,
        embedding_provider=embedding_provider,
        llm_api_key=llm_api_key,
        llm_api_url=llm_api_url,
        llm_model=text("LLM_MODEL", "gemini-3.5-flash-lite"),
        embedding_model=text("EMBEDDING_MODEL", "gemini-embedding-2"),
        price_input_per_million=number("PRICE_INPUT_PER_MILLION", 0.30),
        price_output_per_million=number("PRICE_OUTPUT_PER_MILLION", 2.50),
        monthly_token_budget=integer("MONTHLY_TOKEN_BUDGET", 2_000_000),
        rate_limit_per_minute=integer("RATE_LIMIT_PER_MINUTE", 30),
        login_limit_per_minute=integer("LOGIN_LIMIT_PER_MINUTE", 10),
        session_minutes=integer("SESSION_MINUTES", 30),
        max_question_chars=integer("MAX_QUESTION_CHARS", 500),
        max_body_bytes=integer("MAX_BODY_BYTES", 64_000),
        cache_ttl_seconds=integer("CACHE_TTL_SECONDS", 300),
        offline_delay_ms=integer("OFFLINE_DELAY_MS", 0),
        metrics_token=text("METRICS_TOKEN", ""),
    )
