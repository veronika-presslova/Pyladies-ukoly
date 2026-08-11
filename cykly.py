print("recept na 3 palacinky")

for palacinka in "prvni", "druhou", "treti":
    if palacinka != "druha":
        print("dej na panev olej")
    print("Nalij testo na", palacinka, "palacinku na panev")
    for kolikatou in range(1, 4):
        print("pockej", kolikatou, "minutu")
    print("pockej")
    print("otoc", palacinka, "palacinku")
    for kolikatou in range(1, 4):
        print("pockej", kolikatou, "minutu")
    print("pockej")
    print("sundej", palacinka, "palacinku")
print("hotovo!")

