import os
import socket
import platform
from concurrent.futures import ThreadPoolExecutor

# Function to ping a host and check if it's alive
def is_host_alive(host):
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    command = f"ping {param} 1 {host}"
    response = os.system(command)
    return response == 0

# Function to scan ports on a given host
def scan_port(host, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            result = s.connect_ex((host, port))
            return (port, result == 0)
    except Exception:
        return (port, False)

# Main function to scan a range of hosts and ports
def scan_network(ip_prefix, start_ip, end_ip, port_range):
    for i in range(start_ip, end_ip + 1):
        ip = f"{ip_prefix}.{i}"
        print(f"\nScanning Host: {ip}")
        if is_host_alive(ip):
            print(f"[+] Host {ip} is Alive")
            with ThreadPoolExecutor(max_workers=50) as executor:
                futures = [executor.submit(scan_port, ip, port) for port in port_range]
                for future in futures:
                    port, is_open = future.result()
                    status = "Open" if is_open else "Closed"
                    print(f"   Port {port}: {status}")
        else:
            print(f"[-] Host {ip} is Down or Unreachable")

# Example usage
if __name__ == "_main_":
    ip_prefix = "192.168.1"       # Modify this for your subnet
    start_ip = 1
    end_ip = 10
    port_range = range(20, 1025)  # Modify port range as needed
    scan_network(ip_prefix, start_ip, end_ip, port_range)