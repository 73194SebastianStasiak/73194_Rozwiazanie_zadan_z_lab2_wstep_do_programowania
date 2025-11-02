print("Zadanie 7")

Haslo = "pk47!jy0893"

licznik_znakow = 0
wykrzyknik = False

for znak in Haslo:
    licznik_znakow = licznik_znakow + 1

    if znak == "!":
        wykrzyknik = True

if licznik_znakow == 11 and wykrzyknik == True:
    print("Haslo jest poprawne")
else:
    print("Haslo jest niepoprawne")