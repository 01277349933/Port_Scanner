import socket
from concurrent.futures import ThreadPoolExecutor

def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target, port))

        if result == 0:
            print(f"[OPEN] Port {port}")
        else:
            print(f"[CLOSED] Port {port}")

        sock.close()
    except Exception as e:
        print(f"[ERROR] Port {port}: {e}")


def scan_ports(target, ports):
    print(f"\nScanning target: {target}\n")
    with ThreadPoolExecutor(max_workers=100) as executor:
        for port in ports:
            executor.submit(scan_port, target, port)


if __name__ == "__main__":
    target = input("Enter target (IP or domain): ")
    start_port = int(input("Start port: "))
    end_port = int(input("End port: "))

    ports = range(start_port, end_port + 1)
    scan_ports(target, ports)
