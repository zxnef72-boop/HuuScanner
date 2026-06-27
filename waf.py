import requests

def detect_waf(url):
    print("=" * 60)
    print("                   WAF DetectionV1          ")
    print("=" * 60)

    try:
        response = requests.get(url, timeout=10)

        headers = response.headers
        server = headers.get("Server", "").lower()

        detected = []

        if "cloudflare" in server or "cf-ray" in headers:
            detected.append("Cloudflare")

        if "sucuri" in server or "x-sucuri-id" in headers:
            detected.append("Sucuri")

        if "akamai" in server:
            detected.append("Akamai")

        if "imperva" in server or "x-iinfo" in headers:
            detected.append("Imperva")

        if "aws" in server or "awselb" in server:
            detected.append("AWS WAF")

        if detected:
            for waf in detected:
                print(f"[✔] {waf}")
            return ", ".join(detected)

        else:
            print("[!] WAF tidak terdeteksi")
            return "Tidak Terdeteksi"

    except Exception as e:
        print("WAF Error:", e)
        return "Unknown"