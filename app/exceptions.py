from __future__ import annotations


class CustomExceptionA(Exception):
    def __init__(self, message: str, status_code: int = 400, error_code: str = "CUSTOM_A") -> None:
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        super().__init__(message)


class CustomExceptionB(Exception):
    def __init__(self, message: str, status_code: int = 404, error_code: str = "CUSTOM_B") -> None:
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        super().__init__(message)