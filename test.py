# soucet = 0

# for cislo in 8, 45, 9, 21:
#     soucet = soucet + cislo

# print(soucet)

# from turtle import shape, forward, left, right, exitonclick
# shape("turtle")
# forward(60)
# left(120)
# forward(60)
# left(120)
# forward(60)
# left(120)
# exitonclick()

# odpoved = input('Řekni Ááá! ')
# while odpoved != 'Ááá':
#     print('Špatně, zkus to znovu')
#     odpoved = input('Řekni Ááá! ')

# from random import randrange

# while True:
#     print('Číslo je', randrange(10000))
# #     print('(Počkej, než se počítač unaví...)')¨
# while True:
#     odpoved = input('Řekni Ááá! ')
#     if odpoved == 'Ááá':
#         print('Bééé')
#         break
#     print('Špatně, zkus to znovu')

# print('Hotovo, ani to nebolelo.')

# heslo = "klokan prileti v breznu"
# while True:
#     odpoved = input("Jake je heslo?: ")
#     if odpoved == heslo:
#         print("Spravne!")
#         break

# from random import randrange

# while True:
#     tah_na_cloveka = input("kamen, nuzky, papir, ted!: ")
#     tah_pocitac = randrange(3)
#     if tah_pocitac == 0:
#         print("kamen")
#     elif tah_pocitac == 1:
#         print("nuzky")
#     else:
#         print("papir")
        
#     np = 1
#     kp = 0
#     pp = 2
#     nc = "nuzky"
#     kc = "kamen"
#     pc = "papir"

#     if (tah_na_cloveka == nc and tah_pocitac == np) or (tah_na_cloveka == kc and tah_pocitac == kp) or (tah_na_cloveka == pc and tah_pocitac == pp):
#         print("plichta")
#     elif (tah_na_cloveka == nc and tah_pocitac == kp) or (tah_na_cloveka == kc and tah_pocitac == pp) or (tah_na_cloveka == pc and tah_pocitac == np):
#         print("Pocitac vyhral")
#     elif (tah_na_cloveka == pc and tah_pocitac == kp) or (tah_na_cloveka == nc and tah_pocitac == pp) or (tah_na_cloveka == kc and tah_pocitac == np):
#         print("Vyhral jsi")

#     odpoved = input("Dalsi kolo?: ")
#     if odpoved == "ne" or odpoved == "Ne":
#         print("konec hry")
#         break







# from random import randrange

# tah_na_cloveka = input("kamen, nuzky, papir, ted!: ")
# tah_pocitac = randrange(3)
# if tah_pocitac == 0:
#     print("kamen")
# elif tah_pocitac == 1:
#     print("nuzky")
# else:
#     print("papir")


# if tah_na_cloveka == tah_pocitac:
#     print("plichta")
# elif tah_na_cloveka == "nuzky":
#     print("Pocitac vyhral")
# elif tah_na_cloveka == "papir":
#     print("Vyhral jsi")
# else:
#     print("no idea, zkus to znovu")

# from math import inf
# cislo = inf
# pocet_iteraci = 0
# while True:
#     vstup = int(input("Zadej cislo: "))
#     pocet_iteraci = pocet_iteraci + 1
#     if vstup == 0:
#         print(cislo)
#         print("konec")
#         break
#     elif vstup < cislo:
#         cislo = vstup
#         print(cislo)
# from random import randrange

# vyherce_id = 0
# vyherni_pocet_hodu = 0
# for hrac_id in range(1, 5):
#     pocet_hodu = 0
#     print("ted hraje hrac cislo: ", hrac_id)
#     while True:
#         hod = randrange(1, 7)
#         pocet_hodu = pocet_hodu + 1
#         print(hod)
#         if hod == 6:
#             break
    
#     if pocet_hodu > vyherni_pocet_hodu:
#         vyherce_id = hrac_id
#         vyherni_pocet_hodu = pocet_hodu
# print("vyherce je: ", vyherce_id)

prvni_cislo = int(input("Prvni cislo: "))
druhe_cislo = int(input("druhe cislo: "))
operace = input("operace?: ")
vysledek = None
if operace == "+":
    vysledek = prvni_cislo + druhe_cislo
elif operace == "-":
    vysledek = prvni_cislo - druhe_cislo
elif operace == "*":
    vysledek = prvni_cislo * druhe_cislo
elif operace == "/":
    vysledek = prvni_cislo / druhe_cislo
else:
    print("Nerozumim, operace musi byt +, -, /, * !")
    
if vysledek != None:
    print(prvni_cislo, operace, druhe_cislo, "=", vysledek)

# for radek in range(4):
#     if radek == 0:
#         print("prvni radek")
#     else:
#         print("neni prvni")


