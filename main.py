from utils import banner
from port_scanner import run_port_scanner
from brute_force import brute_force
from report_generator import generate_report
from dashboard import show_dashboard

def main():
    banner()

    target = input("Enter Target IP: ")

    # Port Scan
    open_ports = run_port_scanner(target)

    # Brute Force
    brute_result = brute_force("admin", "wordlist.txt")

    # Report
    generate_report(open_ports, brute_result)

    # Dashboard
    show_dashboard(open_ports)

if __name__ == "__main__":
    main()