"""
Password strength analyzer
Educational tool with clear explanations
"""

import re
from colorama import Fore, Style

COMMON_WORDS = {"password", "123456", "qwerty", "admin", "letmein", "welcome", "monkey", "dragon"}

def analyze(password):
    score = 0
    feedback = []
    
    length = len(password)
    if length < 8:
        feedback.append("Too short (aim for 12+ characters)")
    elif length >= 12:
        score += 2
        feedback.append("Good length")
    else:
        score += 1
        feedback.append("Acceptable length")
    
    has_lower = bool(re.search(r"[a-z]", password))
    has_upper = bool(re.search(r"[A-Z]", password))
    has_digit = bool(re.search(r"\d", password))
    has_special = bool(re.search(r"[!@#$%^&*(),.?\"::{}|<>]", password))
    
    if has_lower:
        score += 1
    else:
        feedback.append("Add lowercase letters")
    if has_upper:
        score += 1
    else:
        feedback.append("Add uppercase letters")
    if has_digit:
        score += 1
    else:
        feedback.append("Add numbers")
    if has_special:
        score += 1
    else:
        feedback.append("Add special characters")
    
    if password.lower() in COMMON_WORDS:
        score = max(0, score - 3)
        feedback.append("Contains common word - very weak")
    
    # Rough strength
    if score <= 2:
        strength = "Weak"
        color = Fore.RED
    elif score <= 4:
        strength = "Medium"
        color = Fore.YELLOW
    else:
        strength = "Strong"
        color = Fore.GREEN
    
    return strength, color, score, feedback

def run(password):
    print(Fore.YELLOW + f"Analyzing password: {'*' * len(password)}\n")
    strength, color, score, feedback = analyze(password)
    
    print(color + Style.BRIGHT + f"Strength: {strength} (score {score}/6)")
    print(Fore.CYAN + "\nFeedback:")
    for item in feedback:
        print(f"  - {item}")
    
    print(Fore.CYAN + "\nTips: Use a long passphrase or a password manager. Never reuse passwords.")
