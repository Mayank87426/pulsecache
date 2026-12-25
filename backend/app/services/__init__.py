"""Custom service-layer exceptions for PulseCache."""

from __future__ import annotations


class PulseCacheError(Exception):
    """Base exception for PulseCache domain errors."""


class RedisServiceError(PulseCacheError):
    """Raised when Redis is unreachable or a Redis command fails."""


class GeminiServiceError(PulseCacheError):
    """Raised when calling the Gemini API fails or is misconfigured."""


class CacheEntryNotFoundError(PulseCacheError):
    """Raised when a requested cache entry ID does not exist."""
