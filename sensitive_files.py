# sensitive_files.py

import requests
from urllib.parse import urljoin

FILES = [
    "/robots.txt",
    "/sitemap.xml",
    "/favicon.ico",
]

def check_sensitive_files(base_url):
    print("=" * 60)
    print("                  Sensitive Files          ")
    print("=" * 60)

    headers = {
        "User-Agent": "HuuScanner V7"
    }

    for path in FILES:
        url = urljoin(base_url, path)

        try:
            r = requests.get(
                url,
                headers=headers,
                timeout=10,
                allow_redirects=True
            )

            if r.status_code == 200:
                print(f"[✔] {path} ({r.status_code})")
            else:
                print(f"[✖] {path} ({r.status_code})")

        except requests.RequestException:
            print(f"[!] {path} (Connection Failed)")