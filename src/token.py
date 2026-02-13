from typing import Any

from src.token_type import TokenType

class Token:
    def __init__(self, type: TokenType, lexeme: str, literal: Any,) -> None:
        self.type = type
        self.lexeme = lexeme
        self.literal = literal

    def __str__(self) -> str:
        return self.type.value + " " + self.lexeme + " " + str(self.literal)
