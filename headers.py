SECURITY_HEADERS={
"Content-Security-Policy":"Melindungi dari serangan XSS",
"X-Frame-Options":"Melindungi dari Clickjacking",
"Strict-Transport-Security":"Memaksa browser menggunakan HTTPS",
"X-Content-Type-Options":"Mencegah MIME Sniffing",
"Referrer-Policy":"Mengontrol informasi Referrer",
"Permissions-Policy":"Mengontrol akses fitur browser"
}

def check_security_headers(headers):
    print("="*60)
    print("             Security Headers             ")
    print("="*60)
    score=0
    for header,desc in SECURITY_HEADERS.items():
        if header in headers:
            print(f"[✔] {header}")
            score+=1
        else:
            print(f"[✖] {header}")
            print(f"    {desc}")
    return score,len(SECURITY_HEADERS)
