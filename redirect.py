import requests

def check_redirect(url):
    print("=" * 60)
    print("               Redirect Check             ")
    print("=" * 60)

    try:
        response = requests.get(url, timeout=10, allow_redirects=True)

        print("Original URL :", url)
        print("Final URL    :", response.url)

        if response.history:
            print("[✔] Redirect terdeteksi")
        else:
            print("[✔] Tidak ada redirect")

        if response.url.startswith("https://"):
            print("[✔] HTTPS aktif")
        else:
            print("[✖] HTTPS tidak aktif")

    except requests.exceptions.RequestException as e:
        print("[✖] Redirect check gagal")
        print(e)