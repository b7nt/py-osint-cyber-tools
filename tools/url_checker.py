"""
Suspicious URL checker
Educational - checks patterns and public blocklist sources
"""

import re
import requests
from urllib.parse import urlparse
from colorama import Fore, Style

SUSPICIOUS_KEYWORDS = [
    "login", "secure", "account", "verify", "update", "bank", "paypal",
    "signin", "confirm", "suspended", "urgent"
]

def check_patterns(url):
    issues = []
    parsed = urlparse(url)
    domain = parsed.netloc.lower()
    
    if not parsed.scheme.startswith("http"):
        issues.append("Not a standard HTTP(S) URL")
    
    # Shorteners
    shorteners = ["bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly"]
    if any(s in domain for s in shorteners):
        issues.append("URL shortener detected (can hide destination)")
    
    # Suspicious keywords in domain or path
    full = (domain + parsed.path).lower()
    for kw in SUSPICIOUS_KEYWORDS:
        if kw in full:
            issues.append(f"Contains suspicious keyword: '{kw}'")
            break
    
    # IP address instead of domain
    if re.match(r"\d+\.\d+\.\d+\.\d+", domain):
        issues.append("Uses raw IP address instead of domain name")
    
    # Excessive subdomains
    if domain.count(".") > 3:
        issues.append("Many subdomains (possible phishing)")
    
    return issues

def check_blocklist(url):
    # Simple check against a public source (example: URLhaus public API style)
    try:
        # Note: Real implementation would query a proper public API
        # This is a placeholder educational check
        resp = requests.get(
            "https://urlhaus-api.abuse.ch/v1/url/",
            data={"url": url},
            timeout=8
        )
        if resp.status_code == 200:
            data = resp.json()
            if data.get("query_status") == "ok" and data.get("url_status") == "online":
                return True, "Found in URLhaus malware list"
        return False, "Not found in basic blocklist check"
    except Exception:
        return False, "Blocklist check unavailable"

def run(url):
    print(Fore.YELLOW + f"Checking URL: {url}\n")
    
    issues = check_patterns(url)
    blocked, block_msg = check_blocklist(url)
    
    if blocked:
        print(Fore.RED + Style.BRIGHT + f"[!] {block_msg}")
    else:
        print(Fore.GREEN + f"[+] {block_msg}")
    
    if issues:
        print(Fore.RED + "\nSuspicious patterns:")
        for issue in issues:
            print(f"  - {issue}")
    else:
        print(Fore.GREEN + "\nNo obvious suspicious patterns detected.")
    
    print(Fore.CYAN + "\nEducational note: Always verify URLs manually. This is not a complete scanner.")
