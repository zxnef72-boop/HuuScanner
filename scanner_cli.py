# scanner_cli.py
import sys
import logging
from core import WebSecurityScanner

logging.basicConfig(
    level=logging.INFO,
    format='[%(levelname)s] %(message)s'
)

def main():
    if len(sys.argv) < 2:
        print("Usage: python scanner_cli.py <target_url> [--timeout=15] [--ua='...']")
        sys.exit(1)

    target_url = sys.argv[1]

    # Optional: parsing arguemnt (sederhana)
    timeout = 15
    user_agent = None
    for arg in sys.argv[2:]:
        if arg.startswith("--timeout="):
            try:
                timeout = int(arg.split("=", 1)[1])
            except ValueError:
                pass
        elif arg.startswith("--ua="):
            user_agent = arg.split("=", 1)[1]

    scanner = WebSecurityScanner(target_url, timeout=timeout, user_agent=user_agent)
    scanner.run()


if __name__ == "__main__":
    main()
