stastna = input("jsi stastna?: ")
bohata = input("jsi bohata?: ")

if stastna == "ano":
    # tohle se provede, kdyz jsem stastna
    if bohata == "ano":
        print("gratuluji, zavidim.")
    else:
        # jsem stastna, ale nejsem bohata
        print("zkus min utracet.")

else:
    # tohle se provede, kdyz nejsem stastna
    if bohata == "ano":
         print("zkus se vic usmivat.")
    else:
         print("to je mi lito.")

if stastna == "ano" and bohata == "ano":
    print("gratuluji, zavidim.")
elif stastna == "ano" and bohata != "ano":
    print("zkus min utracet")
elif stastna != "ano" and bohata == "ano":
    print("zkus se vic usmivat")
elif stastna !="ano" and bohata != "ano":
    print("to je mi lito")