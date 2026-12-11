import secrets
import string


def generuj_haslo(dlugosc):
    # 1. sklej litery, cyfry i znaki specjalne w JEDEN tekst i zapisz w zmiennej znaki
    znaki = string.ascii_letters + string.digits + string.punctuation
    # 2. stwórz puste hasło
    haslo = ""
    # 3. powtórz dlugosc razy: wylosuj znak ze znaki i doklej do hasła
    for _ in range(dlugosc):
        haslo = haslo + secrets.choice(znaki)
    # 5. zwróć hasło
    return  haslo


# 6. zapytaj o długość (pamiętaj o int) i wywołaj funkcję i wypisz wynik
dlugosc = int(input("Długość? "))
if dlugosc < 8:
    print("Za krótkie! Minimum 8 znaków.")
else:
    wynik = generuj_haslo(dlugosc)
    print(wynik)