print("Zadanie 1")

punkty = int(input("Podaj Liczbę zdobytych punktów: "))

if punkty > 80:
    print("Zaliczyłeś egzamin w terminie 0")
elif punkty >= 50:
    print("Zaliczyłeś egzamin. Możesz poprawić egzamin")
else:
    print("Niezaliczyłeś egzaminu, musisz go poprawić")