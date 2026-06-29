class AIException(Exception):
    """Base exception for AI Orchestration Core."""
    pass

class APIKeyMissingError(AIException):
    """Raised when an API key is not configured for a provider."""
    pass

class ProviderAPIError(AIException):
    """Raised when the provider API returns an error or fails to connect."""
    pass

class ResponseValidationError(AIException):
    """Raised when the provider's response fails JSON schema validation."""
    pass

class NoProviderAvailableError(AIException):
    """Raised when all active providers have failed."""
    pass
