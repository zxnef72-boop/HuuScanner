import socket


def check_dns(domain):
    print("=" * 60)
    print("                  DNS Information            ")
    print("=" * 60)

    try:
        ip = socket.gethostbyname(domain)

        print(f"[✔] Domain : {domain}")
        print(f"[✔] IPv4   : {ip}")

        try:
            reverse_dns = socket.gethostbyaddr(ip)[0]
            print(f"[✔] Reverse DNS : {reverse_dns}")
        except (socket.herror, socket.gaierror):
            reverse_dns = None
            print("[!] Reverse DNS : Tidak tersedia")

        return {
            "domain": domain,
            "ip": ip,
            "reverse_dns": reverse_dns
        }

    except socket.gaierror:
        print("[✖] DNS lookup gagal")

        return {
            "domain": domain,
            "ip": None,
            "reverse_dns": None
        }