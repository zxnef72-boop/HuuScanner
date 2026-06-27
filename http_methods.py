import requests

def check_http_methods(url):
    print("=" * 60)
    print("                 HTTP Methods            ")
    print("=" * 60)

    try:
        response = requests.options(
            url,
            timeout=10,
            allow_redirects=True
        )

        allow = response.headers.get("Allow")

        if not allow:
            print("[!] Header Allow tidak dikirim server.")
            return

        methods = [m.strip().upper() for m in allow.split(",")]

        print("Allowed Methods:")
        for method in methods:
            print(f"[✔] {method}")

        print("-" * 60)

        dangerous = ["PUT", "DELETE", "TRACE", "CONNECT"]

        for method in dangerous:
            if method in methods:
                print(f"[!] {method} diizinkan")
            else:
                print(f"[✔] {method} tidak diizinkan")

    except Exception as e:
        print("HTTP Methods Error:", e)