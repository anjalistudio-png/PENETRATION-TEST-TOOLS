import socket
import threading
from utils import success, warning

open_ports = []

def scan_port(target, port):
    try:
        sock = socket.socket()
        sock.settimeout(1)
        result = sock.connect_ex((target, port))

        if result == 0:
            try:
                sock.send(b"HEAD / HTTP/1.1\r\n\r\n")
                banner = sock.recv(1024).decode().strip()
            except:
                banner = "Unknown Service"

            success(f"Port {port} OPEN → {banner}")
            open_ports.append((port, banner))

        sock.close()
    except:
        pass

def run_port_scanner(target):
    threads = []

    for port in range(1, 1025):
        t = threading.Thread(target=scan_port, args=(target, port))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    return open_ports