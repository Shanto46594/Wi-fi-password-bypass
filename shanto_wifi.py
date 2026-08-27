import os
import time
import json
import subprocess

# Terminal Colors
GREEN = "\033[1;32m"
CYAN = "\033[1;36m"
YELLOW = "\033[1;33m"
RED = "\033[1;31m"
RESET = "\033[0m"

def clear():
    os.system('clear')

def show_banner():
    clear()
    banner = f"""{CYAN}
  ██████╗ ██╗  ██╗██████╗ ███╗   ██╗████████╗██████╗ 
  ██╔════╝ ██║  ██║██╔══██╗████╗  ██║╚══██╔══╝██╔══██╗
  ███████╗ ███████║███████║██╔██╗ ██║   ██║   ██║  ██║
  ╚════██║ ██╔══██║██╔══██║██║╚██╗██║   ██║   ██║  ██║
  ███████║ ██║  ██║██║  ██║██║ ╚████║   ██║   ██████╔╝
  ╚══════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝   ╚═╝   ╚═════╝ 
{RESET}{YELLOW}       --- SYSTEM CONTROL & NETWORK SCANNER ---{RESET}\n"""
    print(banner)

def scan_wifi_list():
    show_banner()
    print(f"{YELLOW}[*] Scanning for nearby Wi-Fi networks...{RESET}\n")
    
    try:
        result = subprocess.run(['termux-wifi-scaninfo'], capture_output=True, text=True)
        if result.returncode != 0:
            print(f"{RED}[!] Termux:API is missing or Location is turned OFF.{RESET}")
            input("\nPress Enter to return to main menu...")
            return
        
        networks = json.loads(result.stdout)
        if not networks:
            print(f"{RED}[!] No Wi-Fi networks detected.{RESET}")
            input("\nPress Enter to return to main menu...")
            return

        print(f"{GREEN}[+] Found {len(networks)} Wi-Fi Networks:{RESET}\n")
        print(f"{CYAN}{'SL':<5} | {'SSID (Wi-Fi Name)':<25} | {'Signal'}{RESET}")
        print("-" * 45)

        wifi_map = {}
        for idx, wifi in enumerate(networks, start=1):
            ssid = wifi.get('ssid', 'Hidden Network') or 'Hidden Network'
            rssi = wifi.get('rssi', 'N/A')
            wifi_map[str(idx)] = ssid
            print(f"{YELLOW}{idx:<5}{RESET} | {ssid:<25} | {rssi} dBm")

        print("-" * 45)
        print(f"\n{CYAN}[Enter Serial Number (e.g. 1, 2) to View Info, or '0' for Home Menu]{RESET}")
        choice = input("Select Option: ").strip()

        if choice == '0':
            return
        elif choice in wifi_map:
            selected_ssid = wifi_map[choice]
            show_banner()
            print(f"{GREEN}[INFO] Selected Network: {selected_ssid}{RESET}\n")
            print(f"{RED}[SECURITY NOTICE]: Real Wi-Fi attack is blocked for router security limits.{RESET}")
            print(f"Brute-force testing is impossible due to rate-limits & OS permissions.")
            input("\nPress Enter to go back...")
        else:
            print(f"{RED}[!] Invalid choice.{RESET}")
            time.sleep(1)

    except Exception as e:
        print(f"{RED}[!] Error: {e}{RESET}")
        input("\nPress Enter to return...")

def main_menu():
    while True:
        show_banner()
        print(f"{GREEN}[1]{RESET} Auto Scan & Refresh Wi-Fi List")
        print(f"{GREEN}[2]{RESET} Select Wi-Fi by Serial Number")
        print(f"{GREEN}[0]{RESET} Exit Program\n")
        
        choice = input("Enter option: ").strip()

        if choice == '1':
            print(f"\n{YELLOW}[*] Starting scanner... Press Ctrl+C to stop auto-refresh.{RESET}")
            time.sleep(1)
            try:
                while True:
                    scan_wifi_list()
                    print(f"\n{YELLOW}[i] Auto refreshing in 5 seconds...{RESET}")
                    time.sleep(5)
            except KeyboardInterrupt:
                continue
        elif choice == '2':
            scan_wifi_list()
        elif choice == '0':
            print(f"\n{GREEN}[+] Exiting... Goodbye SHANTO!{RESET}")
            break
        else:
            print(f"{RED}[!] Invalid Selection!{RESET}")
            time.sleep(1)

if __name__ == "__main__":
    main_menu()
    
