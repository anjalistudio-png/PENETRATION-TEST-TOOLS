from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

def banner():
    print(Fore.GREEN + """
====================================
   PENTEST TOOLKIT - By Anjali
====================================
""")

def success(msg):
    print(Fore.GREEN + "[+] " + msg)

def warning(msg):
    print(Fore.YELLOW + "[!] " + msg)

def error(msg):
    print(Fore.RED + "[-] " + msg)

def check_vulnerability(port):
    risky_ports = {
        21: "FTP (Brute-force risk)",
        23: "Telnet (Unencrypted login)",
        445: "SMB (WannaCry risk)",
        3389: "RDP (Brute-force risk)"
    }

    if port in risky_ports:
        return f"⚠️ {risky_ports[port]}"
    return None