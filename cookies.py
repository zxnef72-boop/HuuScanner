def check_cookies(response):
    print("=" * 60)
    print("               Cookie Security               ")
    print("=" * 60)

    cookies = response.cookies

    if len(cookies) == 0:
        print("[!] Tidak ada cookie yang dikirim server.")
        return 0, 0

    score = 0
    total = 0

    for cookie in cookies:

        print(f"\nCookie : {cookie.name}")

        # Secure
        total += 1
        if getattr(cookie, "secure", False):
            print("[✔] Secure")
            score += 1
        else:
            print("[✖] Secure")

        # HttpOnly
        total += 1
        httponly = cookie.has_nonstandard_attr("HttpOnly")

        if httponly:
            print("[✔] HttpOnly")
            score += 1
        else:
            print("[✖] HttpOnly")

        # SameSite
        total += 1
        samesite = None

        if hasattr(cookie, "_rest"):
            samesite = cookie._rest.get("SameSite")

        if samesite:
            print(f"[✔] SameSite = {samesite}")
            score += 1
        else:
            print("[✖] SameSite")

    print()
    print(f"Cookie Security Score : {score}/{total}")

    return score, total