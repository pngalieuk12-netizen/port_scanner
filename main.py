from scanner import scan_range
from utils import validate_ip, validate_ports

ip = input("Entrer l'adresse IP : ")
start = int(input("Port début : "))
end = int(input("Port fin : "))

if not validate_ip(ip):
    print("IP invalide ")
    exit()

if not validate_ports(start, end):
    print("Ports invalides ")
    exit()

print(f"\nScan de {ip} en cours...\n")

ports = scan_range(ip, start, end)

print("\nRésumé des ports ouverts :")
if ports:
    for p in ports:
        print(f"✔️ Port {p} ouvert")
else:
    print("Aucun port ouvert ")