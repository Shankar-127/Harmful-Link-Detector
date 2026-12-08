
import re
from urllib.parse import urlparse

SHORTENERS = [
    "bit.ly", "tinyurl.com", "t.co",
    "goo.gl", "ow.ly", "is.gd"
]

SUSPICIOUS_WORDS = [
    "login", "verify", "password",
    "banking", "account", "free",
    "update", "secure", "gift",
    "payment"
]

def detect_link(url):
    result = {
        "url": url,
        "status": "SAFE",
        "reasons": []
    }

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    try:
        parsed = urlparse(url)
        domain = parsed.hostname or ""

        if not domain:
            raise ValueError("Invalid domain")

        if parsed.scheme != "https":
            result["reasons"].append("Not using HTTPS")

        if domain in SHORTENERS:
            result["reasons"].append(
                "URL shortener detected"
            )

        if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", domain):
            result["reasons"].append(
                "IP address used instead of domain"
            )

        if "@" in url:
            result["reasons"].append(
                "Contains suspicious @ symbol"
            )

        if len(url) > 100:
            result["reasons"].append(
                "Unusually long URL"
            )

        for word in SUSPICIOUS_WORDS:
            if word in url.lower():
                result["reasons"].append(
                    f"Suspicious keyword: {word}"
                )

        if len(parsed.netloc.split(".")) > 4:
            result["reasons"].append(
                "Unusually many subdomains"
            )

        if result["reasons"]:
            result["status"] = "SUSPICIOUS"

    except Exception:
        result["status"] = "DANGEROUS"
        result["reasons"].append("Invalid URL")

    return result
