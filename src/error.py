from enum import Enum

class ErrorType(Enum):
    SyntaxError = 1
    ScanError = 2

class ErrorSeverity(Enum):
    CRITICAL = 1
    WARNING = 2


class Error:
    def __init__(
            self,
            type: ErrorType,
            severity: ErrorSeverity,
            message: str,
    ) -> None:
        self.type = type
        self.severity = severity
        self.message = message
