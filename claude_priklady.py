# pc vymysli nahodne cislo 1 -10 a uzivatel ho zkousi uhodnout, program rekne jestli je tip spravne nebo spatne a po konci hry vypise pocet pokusu, ktere uzivatel potreboval k uhadnuti

# from random import randrange

# pokus = 0
# pc_cislo = randrange(1, 11)
# while True:
#     pokus = pokus + 1
#     tip = int(input("Jake si myslim cislo?: "))
#     if tip != pc_cislo:
#         print("Hadej znovu!")
#     elif tip == pc_cislo:
#         print("Spravne")
#         print("Potreboval jsi k tomu: ", pokus, "pokusu")
#         break
    
# for cislo in range(1, 31):
#     if cislo % 3 == 0 and cislo % 5 == 0:
#         print("FizzBuzz")
#     elif cislo % 5 == 0:
#         print("Buzz")
#     elif cislo % 3 == 0:
#         print("Fizz")
#     else:
#         print(cislo)

# prvni_cislo = int(input("Rekni prvni cislo: "))
# druhe_cislo = int(input("Rekni druhe cislo: "))
# operace = input("Vyber operaci: ")

# if operace == "+":
#     vysledek = prvni_cislo + druhe_cislo
#     print(prvni_cislo, "+", druhe_cislo, "=", vysledek)
# elif operace == "-":
#     vysledek = prvni_cislo - druhe_cislo
#     print(prvni_cislo, "-", druhe_cislo, "=", vysledek)
# elif operace == "*":
#     vysledek = prvni_cislo * druhe_cislo
#     print(prvni_cislo, "*", druhe_cislo, "=", vysledek)
# elif operace == "/":
#     vysledek = prvni_cislo / druhe_cislo
#     print(prvni_cislo, "/", druhe_cislo, "=", vysledek)

# tajne heslo, max tri pokusy!
# heslo = "klokan prileti v breznu"
# pokus = 0
# while True:
#     heslo_uzivatel = input("Jake je heslo?: ")
#     if heslo == heslo_uzivatel:
#         print("Pristup povolen")
#         break
#     else:
#         pokus = pokus + 1
#         if pokus >= 3:
#             print("Pristup odepren")
#             break
# from random import randrange

# spravne = 0
# spatne = 0

# for priklad in range(1, 6):
#     prvni_cislo = randrange(1, 101)
#     druhe_cislo = randrange(1, 101)
#     operator = randrange(1,5)
#     if operator == 1:
#         operator = "+"
#     elif operator == 2:
#         operator = "-"
#     elif operator == 3:
#         operator = "*"
#     elif operator == 4:
#         operator = "/"

#     if operator == "+":
#         vysledek = prvni_cislo + druhe_cislo
#     elif operator == "-":
#         vysledek = prvni_cislo - druhe_cislo
#     elif operator == "*":
#         vysledek = prvni_cislo * druhe_cislo
#     elif operator == "/":
#         vysledek = prvni_cislo / druhe_cislo

#     otazka = str(prvni_cislo) + operator + str(druhe_cislo) + "=" 
#     odpoved = float(input(otazka))


#     if odpoved == vysledek:
#         print("mas to spravne!")
#         spravne = spravne + 1
#     else:
#         spatne = spatne + 1
#         print("mas to spatne!, spravne odpoved je", vysledek)
    
# print("Mas", spravne, "spravne z", spravne + spatne )

# priklady claude den druhy

# print("Ahoj uzivateli!")
# jmeno = input("Jak se jmenujes?: ")
# vek = int(input("Kolik je ti let?"))

# if vek < 18:
#     print("Jsi mladistvy!")
# elif vek == 18:
#     print("Prave jsi dospel!!")
# else:
#     print("Jsi dospely!")
    


# cislo = [5, 7, 12, 17, 19]
# soucet = 0
# for kolo in cislo:
#     soucet = soucet + kolo

# print(soucet)

# tajne = 7
# while True:
#     pokus = int(input("Hadej cislo: "))
#     if pokus > tajne:
#         print("mene!")
#     elif pokus < tajne:
#         print("Vice")
#     else:
#         print("Skvele, konec hry!")
#         break

# uzivatel = "admin"
# heslo = "1234"
# pokus = 3
# while True:
#     jmeno = input("Jmeno: ")
#     heslo_B = input("Heslo: ")
#     if jmeno != uzivatel or heslo != heslo_B:
#         pokus = pokus - 1
#         print("Zbyva pokus: ", pokus)
#         if pokus == 0:
#             print("Pristup zamitnut")
#             break
#     else:
#         print("Pristup povolen")
#         break


# zadani = int(input("Zadej cislo: "))
# while True:
#     if zadani < 1:
#         print("Zadej cislo vetsi nez 0")
#         zadani = int(input("Zadej cislo: "))
#     else:
#         print(zadani)
#         zadani = zadani - 1
#         if zadani == 0:
#             print("konec")
#             break
   
# def je_plnolety(vek):
#     if vek >= 18:
#         return True
#     else:
#         return False
# vek = int(input("Zadej svůj věk: "))
# print(je_plnolety(vek))

# def pozdrav_uzivatele(jmeno):
#     return("Ahoj, " + jmeno + "! Vitej!")

# jmeno = input("Zadej sve jmeno: ")
# print(pozdrav_uzivatele(jmeno))

# def vypocti_obvod_kruhu(polomer):
#     return 2 * 3.14 * polomer
# polomer = float(input("Zadej polomer kruhu: "))
# print(vypocti_obvod_kruhu(polomer))


# Vytvoř funkci pocet_vterin, která bude mít dva argumenty: čas v minutách a čas ve vteřinách. A bude vracet celkový počet vteřin

# def pocet_vterin(minuta, sekunda):
#     minuta_na_vteriny = 60 * minuta
#     return sekunda + minuta_na_vteriny
# print("pocet vterin: ", pocet_vterin(2, 30))


# Napiš funkci, která vrátí maximální hodnotu ze tří zadaných čísel. Zjištění maxima naprogramuj sama, pomocí příkazů if.
# def max_hodnota(cislo_a, cislo_b, cislo_c):
#     if cislo_a >= cislo_b and cislo_a >= cislo_c:
#         return cislo_a
#     elif cislo_b >= cislo_a and cislo_b >= cislo_c:
#         return cislo_b
#     else:
#         return cislo_c
# print(max_hodnota(77, 77, 12))
# co se stane, když dám 
# print(max_hodnota(77, 77, 12))?
# jak to opravit?




# Vytvoř funkci, která spočítá Body Mass Index pro kočky. Vstupem (parametry) funkce bude obvod hrudníku (cm) a délka zadní nohy od kolena ke kotníku (cm). Funkce vrátí číslo feline body mass index (fBMI).

# Postup výpočtu fBMI: 1. Vydělit obvod hrudníku 0.7062 a odečíst délku nohy. 2. Vydělit výsledek 0.9156. 3. Od výsledku bodu 2 odečíst délku nohy.
# def feline_bmi(obvod_hrudniku, delka_nohy):
#     vysledek = ((obvod_hrudniku / 0.7062) - delka_nohy) / 0.9156
#     vysledek = vysledek - delka_nohy
#     return vysledek
# print("Feline Body Mass is: ", feline_bmi(30, 10))

# from turtle import forward, left, exitonclick, penup, pendown

# def nakresli_n_uhelnik(pocet_stran):
#     delka_strany = 200/pocet_stran
#     doleva = (180 - (180 * (1 - 2/pocet_stran)))
#     for n_uhelnik in range(pocet_stran):
#         forward (delka_strany)
#         left(doleva)
#     penup()
#     forward(100)
#     pendown()
# for pocet_stran in range(5, 9):
#     nakresli_n_uhelnik(pocet_stran)
# exitonclick()

#Napiš funkci, která s pomocí cyklu for a příkazu if vypíše z jednotlivých 'X' a mezer následující obrazec:
# def ramecek():
#     for radek in range(1,7):
#         for sloupec in range(1,7):
#             if radek == 1 or radek == 6 or sloupec == 1 or sloupec == 6:
#                 print("X",end = " ")
#             else:
#                 print(" ", end = " ")
#         print()
# ramecek()

from random import randrange

vyherce_id = 0
vyherni_pocet_hodu = 0

def hazej_kostkou():        
    pocet_hodu = 0
    while True:
        hod = randrange(1, 7)
        pocet_hodu = pocet_hodu + 1
        if hod == 6:
            break
    return pocet_hodu

for hrac_id in range(1, 5):
    print("ted hraje hrac cislo: ", hrac_id)
    pocet_hodu = hazej_kostkou()
    if pocet_hodu > vyherni_pocet_hodu:
        vyherce_id = hrac_id
        vyherni_pocet_hodu = pocet_hodu

print("vyherce je: ", vyherce_id)

#Napiš funkci, která bude mít jako parametr jedno číslo a vrátí "Bum", je-li toto číslo liché, a "Bác", je-li toto číslo sudé.


# Napiš funkci, která bude mít jako parametr jedno číslo (n) a vypíše n řádek. Na prvním řádku bude "Bum", na druhém "Bác", na třetím "Bum", atd. Využij funkci z předchozího úkolu.
# def sude_liche(n):

#     for cislo in range(n):
#         if cislo % 2 == 1:
#             print("Bac")
#         else:
#             print("Bum")
# sude_liche(10)


# def obvod_obdelniku(sirka, vyska):
#     "Vypocita obvod obdelniku dane sirky a vysky"
#     return 2 * (sirka + vyska)

# vypocaty_obvod_obdelniku = obvod_obdelniku(5, 10)
# if vypocaty_obvod_obdelniku > 10:
#    print(vypocaty_obvod_obdelniku)^

# def pozdrav(pozdrav="Ahoj", osloveni="osobo"):
#     print(pozdrav + " " + osloveni + " jak se mas?")

# pozdrav(pozdrav="Cau", osloveni="Veroniko")
# pozdrav()