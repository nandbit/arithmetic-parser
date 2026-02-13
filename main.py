from src.scanner import Scanner
from src.token import Token

def main():
    source: str = "1 + 2 + 3 + 4"
    scanner = Scanner(source=source)
    tokens: list[Token] = scanner.scan_tokens()

    for token in tokens:
        print(token)


if __name__ == "__main__":
    main()
