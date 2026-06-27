import ssl
import socket
from urllib.parse import urlparse
from datetime import datetime


def check_ssl(url):
    print("=" * 60)
    print("SSL Certificate")
    print("=" * 60)

    try:
        hostname = urlparse(url).hostname

        context = ssl.create_default_context()

        with socket.create_connection((hostname, 443), timeout=10) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:

                cert = ssock.getpeercert()

                issuer = dict(x[0] for x in cert["issuer"])
                subject = dict(x[0] for x in cert["subject"])

                print("[✔] HTTPS Certificate Found")
                print(f"Subject     : {subject.get('commonName','Unknown')}")
                print(f"Issuer      : {issuer.get('commonName','Unknown')}")
                print(f"Valid Until : {cert['notAfter']}")

                expire = datetime.strptime(
                    cert["notAfter"],
                    "%b %d %H:%M:%S %Y %Z"
                )

                days = (expire - datetime.utcnow()).days

                print(f"Expires In  : {days} days")
                return "Valid"

    except Exception as e:
        print("[✖] SSL Check Failed")
        print(e)
        return "Tidak Valid"