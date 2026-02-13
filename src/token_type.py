from enum import Enum

class TokenType(Enum):
    NUMBER = "NUMBER"
    MINUS = "MINUS"
    PLUS = "PLUS"
    STAR = "STAR"
    FORWARD_SLASH = "FORWARD_SLASH"
    EOF = "EOF"
