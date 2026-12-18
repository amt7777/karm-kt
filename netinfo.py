import socket

HOST = "127.0.0.1"
PORTY = [135, 445, 6463, 6464, 6465, 6466, 6467, 6468, 6469, 6470, 6471, 6472]

nazwa = socket.gethostname()
ip = socket.gethostbyname(nazwa)

print("=== NETINFO ===")
print(f"Komputer: {nazwa}")
print(f"IP: {ip}")
print("Otwarte porty na 127.0.0.1:")

for port in PORTY:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    try:
        wynik = s.connect_ex((HOST, port))
    finally:
        s.close()

    if wynik == 0:
        print(f"Port {port}: OTWARTY")