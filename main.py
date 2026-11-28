#!/usr/bin/env python3
"""
Educational OSINT & Cybersecurity Learning Tools
CLI entry point
"""

import argparse
import sys
from colorama import init, Fore, Style

init(autoreset=True)

from tools import username_osint, domain_recon, password_strength, url_checker, headers_analyzer

def main():
    parser = argparse.ArgumentParser(
        description="Educational OSINT & Cybersecurity Learning Tools",
        epilog="For educational use only. Use ethically."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Username
    p_user = subparsers.add_parser("username", help="Check username across public sites")
    p_user.add_argument("username", help="Username to check")

    # Domain
    p_dom = subparsers.add_parser("domain", help="Domain recon (WHOIS, DNS, subdomains)")
    p_dom.add_argument("domain", help="Domain to analyze")

    # Password
    p_pass = subparsers.add_parser("password", help="Password strength analyzer")
    p_pass.add_argument("password", help="Password to analyze")

    # URL
    p_url = subparsers.add_parser("url", help="Suspicious URL checker")
    p_url.add_argument("url", help="URL to check")

    # Headers
    p_head = subparsers.add_parser("headers", help="Security headers analyzer")
    p_head.add_argument("url", help="URL to analyze")

    args = parser.parse_args()

    print(Fore.CYAN + Style.BRIGHT + "\n=== Educational OSINT & Cyber Tools ===\n")

    if args.command == "username":
        username_osint.run(args.username)
    elif args.command == "domain":
        domain_recon.run(args.domain)
    elif args.command == "password":
        password_strength.run(args.password)
    elif args.command == "url":
        url_checker.run(args.url)
    elif args.command == "headers":
        headers_analyzer.run(args.url)

if __name__ == "__main__":
    main()
