print("Zadanie 5A")

nazwa_pliku = "notowania_gieldowe.txt"

plik = open(nazwa_pliku, "r")

for linia in plik:
    print(linia)

plik.close()

print("Zadanie 5B")

plik_dop = open(nazwa_pliku, "a")
plik_dop.write("ALR, 113")
plik_dop.close()

plik_ponownie = open(nazwa_pliku, "r")

for linia in plik_ponownie:
    print(linia)

plik_ponownie.close()