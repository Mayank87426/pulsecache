"""Custom service-layer exceptions for PulseCache."""

from __future__ import annotations


class PulseCacheError(Exception):
    """Base exception for PulseCache domain errors."""


class RedisServiceError(PulseCacheError):
    """Raised when Redis is unreachable or a Redis command fails."""


class GeminiServiceError(PulseCacheError):
    """Raised when calling the Gemini LLM API fails or is misconfigured."""

    def __init__(
        self,
        message: str,
        category: str = "api_error",
        http_status: int = 502,
    ) -> None:
        super().__init__(message)
        self.category = category
        self.http_status = http_status


class EmbeddingServiceError(PulseCacheError):
    """Raised when generating query embeddings fails or provider config is invalid."""

    def __init__(
        self,
        message: str,
        category: str = "embedding_error",
        http_status: int = 502,
    ) -> None:
        super().__init__(message)
        self.category = category
        self.http_status = http_status


class IncompatibleEmbeddingError(PulseCacheError):
    """Raised when vectors from different models or dimensions are mixed."""


class CacheEntryNotFoundError(PulseCacheError):
    """Raised when a requested cache entry ID does not exist."""
