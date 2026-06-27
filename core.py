import time
import socket
import traceback
import requests
from urllib.parse import urlparse
from bs4 import BeautifulSoup

from cookies import check_cookies
from sensitive_files import check_sensitive_files
from forms import check_forms
from technologies import detect_technologies
from robots import check_robots
from dns import check_dns
from ssl_check import check_ssl
from http_methods import check_http_methods
from redirect import check_redirect
from security_txt import check_security_txt
from sitemap import check_sitemap
from waf import detect_waf
from report import print_report

try:
    from headers import check_security_headers
except Exception:
    def check_security_headers(headers):
        return 0, 0


class WebSecurityScanner:

    def __init__(self, url, timeout=15, user_agent=None):

        self.url = self._normalize_url(url.strip())
        self.domain = urlparse(self.url).hostname

        if not self.domain:
            raise ValueError("URL tidak valid.")

        self.timeout = timeout

        self.user_agent = user_agent or (
            "Mozilla/5.0 "
            "AppleWebKit/537.36 "
            "Chrome/137.0 Safari/537.36"
        )

    @staticmethod
    def _normalize_url(url):

        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        return url

    def _get_ip(self):

        try:
            return socket.gethostbyname(self.domain)

        except socket.gaierror:
            return "Unknown"

    def _fetch(self):

        headers = {
            "User-Agent": self.user_agent
        }

        start = time.time()

        response = requests.get(
            self.url,
            headers=headers,
            timeout=self.timeout,
            allow_redirects=True
        )

        response.raise_for_status()

        elapsed = round(time.time() - start, 3)

        return response, elapsed

    def run(self):

        try:
  
            start_time = time.time()  
            response, elapsed = self._fetch()

            soup = BeautifulSoup(response.text, "html.parser")

            title = "No Title"

            if soup.title and soup.title.string:
                title = soup.title.string.strip()

            print("\n" + "=" * 50)
            print("TARGET INFO:", self.domain)
            print("=" * 50)
            print("URL           :", self.url)
            print("IP Address    :", self._get_ip())
            print("Status Code   :", response.status_code)
            print("Server        :", response.headers.get("Server", "Unknown"))
            print("Response Time :", elapsed, "s")
            print("Page Size     :", len(response.content), "bytes")
            print("Page Title    :", title)

            score, total = check_security_headers(response.headers)

            print("Security Headers :", f"{score}/{total}")
            print("HTTPS Status     :", "[✔] Active" if self.url.startswith("https://") else "[✖] Inactive")
            print("=" * 50)

            check_sensitive_files(self.url)
            cookie_score, cookie_total = check_cookies(response)
            check_forms(response.text)
            detect_technologies(response)
            check_robots(self.url)
            check_dns(self.domain)
            ssl = check_ssl(self.url)
            check_http_methods(self.url)
            check_redirect(self.url)
            check_security_txt(self.url)
            check_sitemap(self.url)
            waf = detect_waf(self.url)
            scan_time = round(time.time() - start_time, 2)
            print_report({
                "target" : self.domain,
                "https" : "Active" if
            self.url.startswith("https://")
            else "Inactive",
                 "headers" : score,
                 "cookies" : f"{cookie_score}/{cookie_total}",
                 "waf" : waf,
                 "ssl" : ssl,
                 "scan_time": f"{scan_time} s",
            })

        except requests.exceptions.Timeout:
            print("[-] Timeout.")

        except requests.exceptions.ConnectionError:
            print("[-] Connection Error.")

        except requests.exceptions.HTTPError as e:
            print(f"[-] HTTP Error: {e}")

        except requests.exceptions.RequestException as e:
            print(f"[-] Request Error: {e}")
            
            
            
       
    

        except Exception:
            traceback.print_exc()