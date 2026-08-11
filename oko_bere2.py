from random import randrange
soucet = 0

while True:
    a = input("Chces kartu?: ")
    if a == "ne" or a == "Ne":
        print("konec hry")
        break
    otoc_kartu = randrange(2,11)
    print("Vytahl jsi si kartu: ", otoc_kartu)
    soucet = soucet + otoc_kartu
    print("Nyni mas: ", soucet)
    if soucet > 21:
        print("Prohral jsi!")
        break
    elif soucet == 21:
        print("Vyhral jsi!")
        break
    