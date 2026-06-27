from core import WebSecurityScanner

if __name__ == "__main__":
    target = input("Target URL : ")
    scanner = WebSecurityScanner(target)
    scanner.run()