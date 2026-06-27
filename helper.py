# helpers.py
from urllib.parse import urlparse


def extract_domain(url: str) -> str:
    parsed = urlparse(url)
    return parsed.hostname or ""


def is_valid_domain(domain: str) -> bool:
    return bool(domain and "." in domain)
