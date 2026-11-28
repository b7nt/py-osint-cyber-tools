"""
Domain recon tool
Educational - public data only (WHOIS, DNS, crt.sh)
"""

import requests
import whois
import dns.resolver
from colorama import Fore, Style

def get_whois(domain):
    try:
        w = whois.whois(domain)
        return {
            "registrar": w.registrar,
            "creation_date": str(w.creation_date) if w.creation_date else "N/A",
            "expiration_date": str(w.expiration_date) if w.expiration_date else "N/A",
            "name_servers": w.name_servers or [],
        }
    except Exception as e:
        return {"error": str(e)}

def get_dns(domain):
    records = {}
    for rtype in ["A", "AAAA", "MX", "NS", "TXT"]:
        try:
            answers = dns.resolver.resolve(domain, rtype)
            records[rtype] = [str(r) for r in answers]
        except Exception:
            records[rtype] = []
    return records

def get_subdomains(domain):
    try:
        url = f"https://crt.sh/?q=%.{domain}&output=json"
        resp = requests.get(url, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            subs = set()
            for entry in data:
                name = entry.get("name_value", "")
                for sub in name.split("\n"):
                    if sub.endswith(domain) and "*" not in sub:
                        subs.add(sub.lower())
            return sorted(list(subs))[:30]  # limit for readability
        return []
    except Exception:
        return []

def run(domain):
    print(Fore.YELLOW + f"Analyzing domain: {domain}\n")
    
    print(Fore.CYAN + "WHOIS Info:")
    whois_data = get_whois(domain)
    if "error" in whois_data:
        print(Fore.RED + f"  Error: {whois_data['error']}")
    else:
        for k, v in whois_data.items():
            print(f"  {k}: {v}")
    
    print(Fore.CYAN + "\nDNS Records:")
    dns_data = get_dns(domain)
    for rtype, values in dns_data.items():
        if values:
            print(f"  {rtype}: {', '.join(values)}")
        else:
            print(f"  {rtype}: none")
    
    print(Fore.CYAN + "\nSubdomains (from crt.sh, limited):")
    subs = get_subdomains(domain)
    if subs:
        for s in subs:
            print(f"  {s}")
    else:
        print("  None found or error")
    
    print(Fore.CYAN + "\nEducational note: This uses only public sources.")
