def generate_report(open_ports, brute_result):
    with open("report.txt", "w", encoding="utf-8") as file:
        file.write("=== Pentest Report ===\n\n")

        file.write("Open Ports:\n")
        for port, banner in open_ports:
            file.write(f"{port} → {banner}\n")

        file.write("\nBrute Force Result:\n")
        file.write(str(brute_result))

    print("\n[+] Report saved as report.txt")