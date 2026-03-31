import matplotlib.pyplot as plt

def show_dashboard(open_ports):
    if not open_ports:
        print("No open ports to display")
        return

    ports = [p[0] for p in open_ports]
    status = [1] * len(ports)

    plt.figure()

    plt.bar(ports, status)

    plt.xlabel("Open Ports")
    plt.ylabel("Status (1 = Open)")
    plt.title("Port Scan Results")

    # Add labels on bars
    for i, port in enumerate(ports):
        plt.text(port, 1, str(port), ha='center', va='bottom')

    plt.xticks(ports)

    plt.show()