"""
Security headers analyzer
Educational tool - checks common security headers
"""

import requests
from colorama import Fore, Style

IMPORTANT_HEADERS = {
    "Content-Security-Policy": "Helps prevent XSS attacks",
    "Strict-Transport-Security": "Forces HTTPS (HSTS)",
    "X-Frame-Options": "Prevents clickjacking",
    "X-Content-Type-Options": "Prevents MIME sniffing",
    "Referrer-Policy": "Controls referrer information",
    "Permissions-Policy": "Controls browser features",
    "X-XSS-Protection": "Legacy XSS filter (mostly obsolete)",
}

def run(url):
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    
    print(Fore.YELLOW + f"Analyzing security headers for: {url}\n")
    
    try:
        headers = {"User-Agent": "Educational Security Headers Analyzer"}
        resp = requests.get(url, headers=headers, timeout=10, allow_redirects=True)
        
        print(Fore.CYAN + f"Status: {resp.status_code}")
        print(Fore.CYAN + f"Final URL: {resp.url}\n")
        
        present = []
        missing = []
        
        for header, desc in IMPORTANT_HEADERS.items():
            value = resp.headers.get(header)
            if value:
                present.append((header, value[:80] + "..." if len(value) > 80 else value, desc))
            else:
                missing.append((header, desc))
        
        if present:
            print(Fore.GREEN + "Present headers:")
            for h, v, d in present:
                print(f"  {Fore.GREEN}[+] {h}: {v}")
                print(f"      {d}")
        
        if missing:
            print(Fore.YELLOW + "\nMissing recommended headers:")
            for h, d in missing:
                print(f"  {Fore.YELLOW}[-] {h}")
                print(f"      {d}")
        
        score = len(present) / len(IMPORTANT_HEADERS) * 100
        print(Fore.CYAN + f"\nSecurity headers score: {score:.0f}%")
        
    except Exception as e:
        print(Fore.RED + f"Error fetching URL: {e}")
    
    print(Fore.CYAN + "\nEducational note: Missing headers don't always mean insecure, but they are good practice.")
