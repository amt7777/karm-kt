import socket

HOST = "127.0.0.1"
PORTY = [135, 445, 6463, 6464, 8080]

for i in range(len(PORTY)):
    port = PORTY[i]                     # wyciągnij z listy port o numerze slotu i

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        wynik = s.connect_ex((HOST, PORTY[i]))   # dzwonisz pod JEDEN port
    finally:
        s.close()

    if wynik == 0:
        print(f"Port {PORTY[i]}: OTWARTY")
    else:
        print(f"Port {PORTY[i]}: zamknięty")