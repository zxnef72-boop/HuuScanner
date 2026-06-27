import requests
from urllib.parse import urljoin

def check_robots(base_url):
    print("=" * 60)
    print("                    Robots.txt            ")
    print("=" * 60)

    url = urljoin(base_url, "/robots.txt")

    try:
        r = requests.get(url, timeout=10)

        if r.status_code == 200:
            print("[✔] robots.txt ditemukan")
            print(f"URL : {url}")

            lines = r.text.splitlines()

            for line in lines[:10]:
                if line.strip():
                    print(" ", line)

            if len(lines) > 10:
                print(" ...")

        else:
            print(f"[✖] robots.txt tidak ditemukan ({r.status_code})")

    except requests.RequestException as e:
        print("[!] Gagal mengakses robots.txt")
        print(e)