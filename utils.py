import socket

def validate_ip(ip):
    try:
        socket.inet_aton(ip)
        return True
    except:
        return False

def validate_ports(start, end):
    return 0 < start <= end <= 65535