from bs4 import BeautifulSoup


def check_forms(html):
    print("=" * 60)
    print("HTML Forms")
    print("=" * 60)

    soup = BeautifulSoup(html, "html.parser")
    forms = soup.find_all("form")

    if not forms:
        print("[!] Tidak ada form ditemukan.")
        return []

    results = []

    for i, form in enumerate(forms, start=1):

        print(f"\nForm #{i}")

        action = form.get("action", "-")
        method = form.get("method", "GET").upper()

        print(f"Action : {action}")
        print(f"Method : {method}")

        inputs = form.find_all("input")
        print(f"Inputs : {len(inputs)}")

        password = False
        csrf = False

        for inp in inputs:

            tipe = inp.get("type", "text").lower()
            nama = inp.get("name", "").lower()

            if tipe == "password":
                password = True

            if any(x in nama for x in ("csrf", "token", "_token", "nonce")):
                csrf = True

        if password:
            print("[✔] Password Field")
        else:
            print("[!] Password Field : Tidak ada")

        if csrf:
            print("[✔] CSRF Token")
        else:
            print("[✖] CSRF Token Tidak Ditemukan")

        print("-" * 60)

        results.append({
            "action": action,
            "method": method,
            "inputs": len(inputs),
            "password": password,
            "csrf": csrf
        })

    return results