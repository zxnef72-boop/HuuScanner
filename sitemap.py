import requests
from urllib.parse import urlparse

def check_sitemap(url):
    print("=" * 60)
    print("               Sitemap              ")
    print("=" * 60)

    parsed = urlparse(url)

    base_url = f"{parsed.scheme}://{parsed.netloc}"
    sitemap = base_url + "/sitemap.xml"

    try:
        response = requests.get(
            sitemap,
            timeout=10,
            allow_redirects=True
        )

        if response.status_code == 200:
            print("[✔] sitemap.xml ditemukan")
            print("URL  :", sitemap)
            print("Size :", len(response.content), "bytes")

            return True

        else:
            print(f"[✖] sitemap.xml tidak ditemukan ({response.status_code})")
            return False

    except Exception as e:
        print("Sitemap Error:", e)
        return False