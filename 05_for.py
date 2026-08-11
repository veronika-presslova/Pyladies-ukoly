# for cykly budeme neco delat porad dokola, vicekrat
# fukce range dela ze po cyklu opakuje od 0 do 9

for beh in range(10):
    print("bezim po", beh, "-té")

for polozka in "mleko", "olej", "jogurt", "kureci maso":
    print("kup domu", polozka)



pocet_kosticek = int(input("Kolik kosticek lega je potreba?: "))

for kosticka in range(pocet_kosticek):
    print("o", end=" ")
# # end=" "   je printe nedelej na konci nic nech to u sebe a neodrakovavej

# # hodit 4x kostkou a vypisu soucet vsech hodu

from random import randrange

# soucet = 0
# for hod in range(4):
#     padlo = randrange(1, 7)
#     print("Hodil jsem", padlo)
#     soucet = soucet + padlo
#     # jak python vi co je v cestine soucet??
# print("dohromady jsem nahazela", soucet)

# randrange, knihovna import from, musim znat z hlavy? napr funkce random kde ji najdu?

# ukol: hazet kostkou 4x, vypiste nejvetsi cislo ktere padne
nejvetsi = 0
for hod in range(4):
    padlo = randrange(1, 7)
    print("Hodil jsem", padlo)
    if padlo > nejvetsi:
        nejvetsi = padlo
        
print("nejvic jsem hodil", nejvetsi)


print("nejvic jsem hodil", nejvetsi)