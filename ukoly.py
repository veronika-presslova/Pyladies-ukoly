# ukol jizdne 1
# def jizdenka(vek, cena):
#     """na vstupu ma mit funkce v ek a cenu jizdneho, vystup ma byt cena dle vekove skupiny"""
#     if vek  <= 10:
#         cena == 0
#     elif vek <= 18:
#         cena = cena / 2
#     elif vek >= 65:
#         cena = cena / 3
#     return cena

# print(jizdenka(15, 30))  



# ukol 2 Zelva

# from turtle import forward, left, exitonclick

# def zelva():
#     for tri_ctverce in range(3):
#         for ctverec in range(4):
#             forward(50)
#             left(90)
#         left(20)

# zelva()



# ukol 3 fbmi
# Vytvor funkci, ktera spocita Body Mass Index pro kocky
# - vstup: Obvod hrudniku (cm), delka zadni nohy od kolena ke kotniku (cm)
# - vystup - cislo, feline body mass index, ktery se spocita takto:
# spocitani indexu:
# Vydelit obvod hrudniku 0.7062 a odecist delku nohy
# Vydelit vysledek 0.9156
# Od toho odecist delku nohy
# Napis dalsi funkci, ktera ti na zaklade FBMI vrati jak na tom kocka je:
# < 15 Podvyziva
# 15-30 V Norme
# 30-42 Nadvaha
# 42+ Tezka Obezita

# def fbmi(obvod_hrudniku, delka_nohy):
#     """vypocet bmi kocky"""
#     bmi = ((obvod_hrudniku / 0.7062) - delka_nohy) / 0.9156
#     f_bmi = bmi - delka_nohy
#     return f_bmi

# def vysledek_fbmi(hodnota):
#     """vysledek jak na tom kocka je po vypoctu fbmi"""
#     if hodnota < 15:
#         return "podvyziva"
#     elif hodnota <= 30:
#         return "v norme"
#     elif hodnota <= 42:
#         return "nadvaha"
#     else:
#         return "tezka obezita"

# print(vysledek_fbmi(fbmi(55, 12)))



# ukol 4 rodne_cislo
# Napis funkci pro validaci rodneho cisla
# - Vraci True pokud je cislo validni, false pokud nevalidni
# - Rodne cislo je na vstupu jako retezec
# Dej pozor na:
# - Delku cisla (vyhledej si jak v pythonu ziskat delku retezce - retezec je String)
# - validni hodnoty pro dny a mesice (pozor na +50 u mesice u zen)
# - pozice lomitka

# def rodne_cislo(cislo):
#     """validace rodneho cisla"""
#     if len(cislo) != 11:
#         return False
#     if cislo[6] != "/":
#         return False
#     mesic = int(cislo[2] + cislo[3])
#     if mesic < 1 or mesic > 12:
#         if mesic < 51 or mesic > 62:
#             return False
#     den = int(cislo[4] + cislo[5])
#     if den < 1 or den > 31:
#         return False
#     return True
# print(rodne_cislo("905306/1234"))



# ukol 5 kostka
## Napis funkci ktera ma na vstupu pocet hodu kostkou
# Po zavolani program provede pozadovany pocet hodu a vrati prumernou hodnotu hodu
# Potom napis program ktery se uzivatele zepta kolikrat chce hodit
# a zavola tvoji funkci s danym vstupem. Navratova hodnota urcujici
# prumerny hod se pote vypise do konzole

# from random import randrange

# def kostka(pocet_hodu):
#     """vypise prumernou hodnotu hodu"""
#     soucet = 0
#     for hod_kostkou in range(pocet_hodu):
#         soucet = soucet + randrange(1, 7)
#     return soucet / pocet_hodu



# uzivatel_hraje = int(input("Kolik hodu?: "))
# print(kostka(uzivatel_hraje))
    



    


