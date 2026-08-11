from random import randrange

body = 0
print("mas pocet bodu: ", body)
odpoved = input("otocit kartu?: ")
if odpoved == "ano" and odpoved == "Ano":
    karta = randrange(2, 11)
    print("otocila jsi", karta,)
    soucet = body + karta
else:
    odpoved == "ne" and odpoved == "Ne"
    print("hra konci")

print("mas pocet bodu: ", soucet)

# odpoved = (input("chces pokracovat?: "))
# if odpoved == "ne" and odpoved == "Ne":
#     print("hra konci")
# else:
#     odpoved == "ano" and odpoved == "Ano"
#     soucet = randrange(2, 11)
#     print(karta = body + soucet)
#     if soucet > 21:
#         print("prohravas")
#     else:
#         soucet = 21
#         print(vyhravas)

