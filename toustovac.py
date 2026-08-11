print("ahoj ja jsem toustovac")

print("das si toust?")

odpoved = input("tvoje odpoved: ")

from random import randrange

while odpoved != "ano" and odpoved != "Ano":
    
    nahodne_cislo = randrange(1, 3)     
    pecivo = "toust"
    if nahodne_cislo == 1:
        pecivo = "mufin"

    print("to je super!das si", pecivo, "?")
    odpoved = input("tvoje odpoved: ")
print("na, tady mas", pecivo)

# nebo se to da napsat i pres not: 

# while not(odpoved == "ano" or odpoved == "Ano"):
#     print("to je super!das si toust?")
#     odpoved = input("tvoje odpoved: ")
# print("na, tady mas toust")