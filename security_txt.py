import requests
from urllib.parse import urlparse


def check_security_txt(url):
    print("=" * 60)
    print("                    Security.txt         ")
    print("=" * 60)

    p = urlparse(url)
    target = f"{p.scheme}://{p.netloc}/.well-known/security.txt"

    try:
        response = requests.get(target, timeout=10)

        if response.status_code == 200:

            content_type = response.headers.get("Content-Type", "").lower()

            if "text/plain" in content_type:
                print("[✔] security.txt ditemukan")
                print("URL :", target)
            else:
                print("[!] security.txt bukan file text/plain")
                print("URL :", target)

        elif response.status_code == 403:
            print("[!] security.txt akses ditolak (403)")
            print("URL :", target)

        else:
            print(f"[✖] security.txt tidak ditemukan ({response.status_code})")

    except Exception as e:
        print("Security.txt Error:", e)