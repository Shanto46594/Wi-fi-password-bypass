import subprocess
import re

def scan_wifi():
    print("[+] Scanning available Wi-Fi networks...\n")
    try:
        # Executes iwlist scan command to list available networks
        # Note: Requires root permissions in Termux/Linux environment
        result = subprocess.check_output(["su", "-c", "iwdev wlan0 scan"], stderr=subprocess.STDOUT).decode('utf-8')
        
        ssids = re.findall(r'SSID: (.*)', result)
        signals = re.findall(r'signal: (.*)', result)
        
        if ssids:
            print(f"{'No.':<5} | {'Wi-Fi Name (SSID)':<25} | {'Signal Level'}")
            print("-" * 50)
            for idx, (ssid, signal) in enumerate(zip(ssids, signals), start=1):
                print(f"{idx:<5} | {ssid:<25} | {signal}")
        else:
            print("[-] No Wi-Fi networks found or Wi-Fi is turned off.")
            
    except Exception as e:
        print(f"[-] Error scanning networks: {e}")
        print("[!] Note: Wi-Fi scanning via terminal usually requires Root access and enabled Location/Wi-Fi.")

if __name__ == "__main__":
    scan_wifi()
      
