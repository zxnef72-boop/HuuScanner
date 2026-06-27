def detect_technologies(response):
    print("=" * 60)
    print("                  Technologies           ")
    print("=" * 60)

    tech = set()

    server = response.headers.get("Server", "").lower()
    powered = response.headers.get("X-Powered-By", "").lower()
    html = response.text.lower()

    # Server
    if "apache" in server:
        tech.add("Apache")

    if "nginx" in server:
        tech.add("Nginx")

    if "iis" in server:
        tech.add("Microsoft IIS")

    if "cloudflare" in server:
        tech.add("Cloudflare")

    # Backend
    if "php" in powered or "php" in html:
        tech.add("PHP")

    if "asp.net" in powered:
        tech.add("ASP.NET")

    if "laravel" in html:
        tech.add("Laravel")

    if "django" in html:
        tech.add("Django")

    if "flask" in html:
        tech.add("Flask")

    if "wordpress" in html or "wp-content" in html:
        tech.add("WordPress")

    # Frontend
    if "bootstrap" in html:
        tech.add("Bootstrap")

    if "jquery" in html:
        tech.add("jQuery")

    if "react" in html:
        tech.add("React")

    if "vue" in html:
        tech.add("Vue.js")

    if "angular" in html:
        tech.add("Angular")

    if "tailwind" in html:
        tech.add("Tailwind CSS")

    if "font-awesome" in html:
        tech.add("Font Awesome")

    if not tech:
        print("[!] Technology tidak terdeteksi")
        return

    for item in sorted(tech):
        print(f"[✔] {item}")