import socket
import time

def scan_port(ip, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    
    result = sock.connect_ex((ip, port))
    sock.close()
    
    return result == 0

import socket
import time

def scan_port(ip, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    
    result = sock.connect_ex((ip, port))
    sock.close()
    
    return result == 0

def scan_range(ip, start, end):
    open_ports = []
    
    for port in range(start, end + 1):
        if scan_port(ip, port):
            print(f"Port {port} : OUVERT ")
            open_ports.append(port)
        else:
            print(f"Port {port} : FERME ")
        
        time.sleep(0.1)
    
    return open_ports