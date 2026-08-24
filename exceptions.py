"""Custom exception hierarchy for the project.

Provides base exception and specific error types used throughout the codebase.
"""


class ProjectError(Exception):
    """Base class for all custom exceptions in the project."""

    def __init__(self, message: str = "") -> None:
        """Initialize the exception with an optional error message.

        Args:
            message: Human‑readable description of the error.
        """
        super().__init__(message)


class ConfigurationError(ProjectError):
    """Raised when there is an issue with the application configuration."""

    def __init__(self, key: str, message: str = "") -> None:
        """Create a configuration error for a missing or invalid key.

        Args:
            key: The configuration key that caused the error.
            message: Optional additional information.
        """
        full_message = f"Configuration error for '{key}': {message}"
        super().__init__(full_message)
        self.key = key


class ValidationError(ProjectError):
    """Raised when data validation fails."""

    def __init__(self, field: str, message: str) -> None:
        """Initialize with the field that failed validation and a message.

        Args:
            field: Name of the field that did not pass validation.
            message: Explanation of why validation failed.
        """
        super().__init__(f"Validation error on '{field}': {message}")
        self.field = field


class ExternalServiceError(ProjectError):
    """Raised when an external service returns an error or is unreachable."""

    def __init__(self, service_name: str, status_code: int | None = None, message: str = "") -> None:
        """Create an error related to an external service.

        Args:
            service_name: Identifier of the external service.
            status_code: HTTP status code if applicable.
            message: Additional context about the failure.
        """
        base = f"External service '{service_name}' error"
        if status_code is not None:
            base += f" (status {status_code})"
        if message:
            base += f": {message}"
        super().__init__(base)
        self.service_name = service_name
        self.status_code = status_code


__all__ = ["ProjectError", "ConfigurationError", "ValidationError", "ExternalServiceError"]
