#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Evilcaller.py – Advanced Call/SMS Bomber Simulation (Educational)
Inspired by Zphisher UI. No actual calls or messages are sent.
"""

import os
import sys
import time
import random

# ==================== ANSI COLORS ====================
RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
MAGENTA = '\033[95m'
CYAN = '\033[96m'
WHITE = '\033[97m'
RESET = '\033[0m'
BOLD = '\033[1m'

# ==================== GLOBAL HISTORY ====================
history = []

# ==================== CUSTOM EXCEPTION ====================
class ReturnToMainMenu(Exception):
    pass

# ==================== UTILITY FUNCTIONS ====================
def clear():
    os.system('clear' if os.name == 'posix' else 'cls')

def print_banner():
    banner = f"""
{RED}╔══════════════════════════════════════════════════════════╗
{RED}║{WHITE}  ______       _ _    _      _ _                      {RED}║
{RED}║{WHITE} |  ____|     (_) |  | |    | | |                     {RED}║
{RED}║{WHITE} | |__   _ __  _| |  | | ___| | | ___  ___  ___ _ __ {RED}║
{RED}║{WHITE} |  __| | '_ \| | |  | |/ _ \ | |/ _ \/ __|/ _ \ '__|{RED}║
{RED}║{WHITE} | |____| | | | | |  | |  __/ | | (_) \__ \  __/ |   {RED}║
{RED}║{WHITE} |______|_| |_|_|_|  |_|\___|_|_|\___/|___/\___|_|   {RED}║
{RED}║{WHITE}                                                      {RED}║
{RED}║{GREEN}          🔥 EVIL CALLER – EDUCATIONAL SIMULATION 🔥   {RED}║
{RED}╚══════════════════════════════════════════════════════════╝{RESET}
    """
    print(banner)

def loading_animation():
    print(f"\n{CYAN}[*] Initializing modules...{RESET}")
    total = 50
    for i in range(total + 1):
        percent = int((i / total) * 100)
        bar = '█' * i + '░' * (total - i)
        sys.stdout.write(f'\r{CYAN}{bar} {percent}%{RESET}')
        sys.stdout.flush()
        time.sleep(0.03)
    print(f"\n{GREEN}[✓] Evilcaller ready.{RESET}\n")

def confirm_educational():
    while True:
        ans = input(f"{YELLOW}[?] Are you sure you agree to use this tool for educational purposes and for fun, not to attack a victim? (y/n): {RESET}").strip().lower()
        if ans == 'y':
            print(f"{GREEN}[✓] Agreement accepted. Proceeding...{RESET}\n")
            break
        elif ans == 'n':
            print(f"{RED}[!] Exiting. Use responsibly.{RESET}")
            sys.exit(0)
        else:
            print(f"{RED}[!] Invalid input. Please enter y or n.{RESET}")

def press_enter(allow_t=False):
    if allow_t:
        inp = input(f"{CYAN}[>] Press Enter to continue, or 'T' to change settings...{RESET}").strip().upper()
        return inp != 'T'
    else:
        input(f"{CYAN}[>] Press Enter to continue...{RESET}")
        return True

def check_for_q(user_input):
    if user_input.strip().upper() == 'Q':
        raise ReturnToMainMenu()

# ==================== TARGET INPUT ====================
def get_target_details(attack_type):
    print(f"\n{MAGENTA}--- Target Configuration ({attack_type}) ---{RESET}")
    try:
        country_code = input(f"{YELLOW}[+] Enter your country code (without +): {RESET}").strip()
        check_for_q(country_code)
        target_number = input(f"{YELLOW}[+] Enter target phone number (with country code if needed): {RESET}").strip()
        check_for_q(target_number)
        while True:
            try:
                count = input(f"{YELLOW}[+] Enter number of calls/messages to send (max 20): {RESET}").strip()
                check_for_q(count)
                count = int(count)
                if 1 <= count <= 20:
                    break
                else:
                    print(f"{RED}[!] Please enter a number between 1 and 20.{RESET}")
            except ValueError:
                print(f"{RED}[!] Invalid number.{RESET}")
        while True:
            try:
                delay = input(f"{YELLOW}[+] Enter delay time in seconds (recommended 5s): {RESET}").strip()
                check_for_q(delay)
                delay = float(delay)
                if delay >= 0.5:
                    break
                else:
                    print(f"{RED}[!] Delay must be at least 0.5 seconds.{RESET}")
            except ValueError:
                print(f"{RED}[!] Invalid number.{RESET}")
        return country_code, target_number, count, delay
    except ReturnToMainMenu:
        raise

def show_target_details(country_code, target_number, count, delay, attack_type):
    print(f"\n{BLUE}╔══════════════════════════════════════════════════════════╗")
    print(f"║                    TARGET DETAILS                        ║")
    print(f"╠══════════════════════════════════════════════════════════╣")
    print(f"║   Attack type      : {attack_type:<30} ║")
    print(f"║   Country code     : +{country_code:<30} ║")
    print(f"║   Target number    : {target_number:<30} ║")
    print(f"║   Number of attacks: {count:<30} ║")
    print(f"║   Delay per attack : {delay} seconds{' ' * (22 - len(str(delay)))} ║")
    print(f"╚══════════════════════════════════════════════════════════╝{RESET}")

# ==================== ATTACK SIMULATION ====================
def perform_attack(target_number, count, delay, attack_type):
    print(f"\n{GREEN}[+] Starting {attack_type} attack on {target_number}...{RESET}\n")
    for i in range(1, count + 1):
        timestamp = time.strftime('%H:%M:%S')
        print(f"{CYAN}[{i}/{count}] {attack_type} sent to {target_number} at {timestamp}{RESET}")
        history.append(f"{attack_type} to {target_number} at {time.strftime('%Y-%m-%d %H:%M:%S')}")
        time.sleep(delay)
    print(f"\n{GREEN}[✓] {attack_type} attack completed. Total sent: {count}{RESET}\n")

# ==================== MODULES ====================
def sms_bomber():
    clear()
    print_banner()
    print(f"{CYAN}[*] Selected: SMS Bomber{RESET}")
    try:
        details = get_target_details("SMS BOMBER")
    except ReturnToMainMenu:
        return
    country_code, target_number, count, delay = details
    while True:
        clear()
        print_banner()
        show_target_details(country_code, target_number, count, delay, "SMS BOMBER")
        if not press_enter(allow_t=True):
            try:
                details = get_target_details("SMS BOMBER")
            except ReturnToMainMenu:
                return
            country_code, target_number, count, delay = details
        else:
            break
    perform_attack(target_number, count, delay, "SMS")
    press_enter()

def call_bomber():
    clear()
    print_banner()
    print(f"{CYAN}[*] Selected: Call Bomber{RESET}")
    try:
        details = get_target_details("CALL BOMBER")
    except ReturnToMainMenu:
        return
    country_code, target_number, count, delay = details
    while True:
        clear()
        print_banner()
        show_target_details(country_code, target_number, count, delay, "CALL BOMBER")
        if not press_enter(allow_t=True):
            try:
                details = get_target_details("CALL BOMBER")
            except ReturnToMainMenu:
                return
            country_code, target_number, count, delay = details
        else:
            break
    perform_attack(target_number, count, delay, "CALL")
    press_enter()

def show_history():
    clear()
    print_banner()
    print(f"{MAGENTA}                     ATTACK HISTORY{RESET}")
    print(f"{BLUE}══════════════════════════════════════════════════════════{RESET}")
    if not history:
        print(f"{YELLOW}[!] No history yet.{RESET}")
    else:
        for idx, entry in enumerate(history, 1):
            print(f"{GREEN}{idx}.{RESET} {entry}")
    print(f"\n{CYAN}[>] Press Enter to return to main menu.{RESET}")
    input()

# ==================== MAIN LOOP ====================
def main():
    clear()
    print_banner()
    loading_animation()
    confirm_educational()
    press_enter()
    while True:
        try:
            clear()
            print_banner()
            print(f"{WHITE}Select any module:{RESET}")
            print(f"  {GREEN}[1]{RESET} SMS Bomber")
            print(f"  {GREEN}[2]{RESET} Call Bomber")
            print(f"  {GREEN}[3]{RESET} History")
            print(f"  {GREEN}[4]{RESET} Exit")
            print(f"\n{YELLOW}[i] Press Q (then Enter) at any time to return to main menu.{RESET}")
            print(f"{BLUE}────────────────────────────────────────────────────────{RESET}")
            choice = input(f"\n{CYAN}[?] Your choice: {RESET}").strip().upper()
            if choice == '1':
                sms_bomber()
            elif choice == '2':
                call_bomber()
            elif choice == '3':
                show_history()
            elif choice == '4':
                print(f"\n{RED}[!] Exiting Evilcaller. Stay ethical!{RESET}")
                sys.exit(0)
            elif choice == 'Q':
                continue
            else:
                print(f"\n{RED}[!] Invalid choice. Returning to main menu...{RESET}")
                time.sleep(2)
        except ReturnToMainMenu:
            continue
        except KeyboardInterrupt:
            print(f"\n\n{RED}[!] Interrupted by user. Exiting.{RESET}")
            sys.exit(0)

if __name__ == "__main__":
    main()
