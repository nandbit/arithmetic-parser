from typing import Any

from src.token import Token
from src.token_type import TokenType
from src.error import Error, ErrorSeverity, ErrorType



class Scanner:
    def __init__(self, source: str) -> None:
        self.source: str = source
        self.tokens: list[Token] = []
        self.start: int = 0
        self.current: int = 0

    def scan_tokens(self) -> list[Token]:
        while not self.is_at_end():
            self.start = self.current
            self.scan_token()

        eof_token = Token(type=TokenType.EOF, lexeme="", literal=None)
        self.tokens.append(eof_token)

        return self.tokens

    def is_at_end(self) -> bool:
        return self.current >= len(self.source)

    def scan_token(self) -> Error | None:
        c: str = self.advance()

        if c == '+': self.add_token_no_literal(TokenType.PLUS)
        elif c == '-': self.add_token_no_literal(TokenType.MINUS)
        elif c == '*': self.add_token_no_literal(TokenType.STAR)
        elif c == '/': self.add_token_no_literal(TokenType.FORWARD_SLASH)
        elif self.is_digit(c): self.number()
        elif c == ' ': return
        elif c == '\r': return
        elif c == '\t': return
        elif c == '\n': return
        else:
            return Error(
                type=ErrorType.ScanError,
                severity=ErrorSeverity.CRITICAL,
                message="Unexpected character."
            )
        

    def advance(self) -> str:
        c: str = self.source[self.current]
        self.current += 1

        return c

    def peek(self, k: int = 0) -> str:
        if self.current + k >= len(self.source): return '\0'

        return self.source[self.current + k]

    def add_token_no_literal(self, type: TokenType) -> None:
        self.add_token(type, None)

    def add_token(self, type: TokenType, literal: Any) -> None:
        text: str = self.source[self.start : self.current]
        token = Token(type=type, lexeme=text, literal=literal)
        self.tokens.append(token)

    def is_digit(self, c: str) -> bool:
        return c >= '0' and c <= '9'

    def number(self) -> None:
        while self.is_digit(self.peek()):
            self.advance()

        if self.peek() == '.':
            if self.is_digit(self.peek(1)):
                self.advance()

        text: str = self.source[self.start : self.current]

        self.add_token(TokenType.NUMBER, float(text))
