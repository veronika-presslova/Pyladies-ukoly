# delka = int(input("zadej delku kosticky: "))
# for beh in range(delka):
#     print("o", end=" ")

delka = int(input("zadej delku kosticky: "))
sirka = int(input("zadej sirku kosticky: "))

for radek in range(sirka):
    for tuplik in range(delka):
        print("o", end=" ") # jeden radek tupliku
    print()
# pohrat si proc posledni print je odsazeny jak je?
# for cykly???? kombinovat je kolikrat chceme