# Educational OSINT & Cybersecurity Learning Tools

A collection of Python tools for learning OSINT and basic web security concepts.  
**For educational purposes only.** Use ethically and only on public data or systems you own.

## Tools Included

- `username` — Check if a username exists on popular public sites
- `domain` — Basic domain recon (WHOIS, DNS, subdomains)
- `password` — Password strength analyzer with explanations
- `url` — Suspicious URL checker (patterns + public blocklists)
- `headers` — Security headers analyzer

## Installation

```bash
git clone https://github.com/b7nt/py-osint-cyber-tools.git
cd py-osint-cyber-tools
pip install -r requirements.txt
```

## Usage

```bash
python main.py username johndoe
python main.py domain example.com
python main.py password "MyPassword123!"
python main.py url https://example.com
python main.py headers https://example.com
```

## Disclaimer

These tools are for learning and educational use. Always respect privacy, terms of service, and applicable laws. Do not use for unauthorized access or malicious purposes.
