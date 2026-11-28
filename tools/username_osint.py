"""
Username OSINT checker
Educational tool - checks public profile pages only
"""

import requests
from colorama import Fore, Style
from concurrent.futures import ThreadPoolExecutor, as_completed

# Small curated list of public sites (expand as needed)
SITES = {
    "GitHub": "https://github.com/{username}",
    "Twitter/X": "https://x.com/{username}",
    "Instagram": "https://www.instagram.com/{username}/",
    "Reddit": "https://www.reddit.com/user/{username}",
    "Steam": "https://steamcommunity.com/id/{username}",
    "Twitch": "https://www.twitch.tv/{username}",
    "TikTok": "https://www.tiktok.com/@{username}",
    "Pinterest": "https://www.pinterest.com/{username}/",
    "Medium": "https://medium.com/@{username}",
    "GitLab": "https://gitlab.com/{username}",
}

def check_site(name, url, username):
    try:
        full_url = url.format(username=username)
        headers = {"User-Agent": "Mozilla/5.0 (Educational OSINT Tool)"}
        resp = requests.get(full_url, headers=headers, timeout=8, allow_redirects=True)
        
        # Basic detection (improve per site as needed)
        if resp.status_code == 200:
            # Simple heuristics - not perfect but educational
            if username.lower() in resp.text.lower() or resp.status_code == 200:
                return name, full_url, True
        return name, full_url, False
    except Exception:
        return name, url.format(username=username), None

def run(username):
    print(Fore.YELLOW + f"Checking username: {username}\n")
    results = []
    
    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = {
            executor.submit(check_site, name, url, username): name
            for name, url in SITES.items()
        }
        for future in as_completed(futures):
            name, url, found = future.result()
            results.append((name, url, found))
    
    print(Fore.GREEN + "Found:" + Style.RESET_ALL)
    found_any = False
    for name, url, found in sorted(results):
        if found is True:
            print(f"  {Fore.GREEN}[+] {name}: {url}")
            found_any = True
        elif found is False:
            print(f"  {Fore.RED}[-] {name}: not found")
        else:
            print(f"  {Fore.YELLOW}[?] {name}: error / unknown")
    
    if not found_any:
        print(Fore.RED + "\nNo public profiles found with this basic check.")
    print(Fore.CYAN + "\nNote: This is a basic educational checker. Results may have false positives/negatives.")
