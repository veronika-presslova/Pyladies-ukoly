print("Odpovidej ano nebo ne!")

stastna_retezec = input("Jsi stastna?: ")
if stastna_retezec == "ano" or stastna_retezec == "Ano":
    stastna = True
elif stastna_retezec == "ne" or stastna_retezec == "Ne":
    stasnta = False
else:
    print("Nerozumim!")

bohata_retezec = input("Jsi bohata?: ")
if bohata_retezec == "ano" or bohata_retezec == "Ano":
    bohata = True
elif bohata_retezec == "ne" or bohata_retezec == "Ne":
    bohata = False
else:
    print("Nerozumim!")

if bohata and stastna:
    print("To ti zavidim!")
elif bohata:
    print("zkus se vic usmivat!")
elif stastna:
    print("zkus min utracet")
else:
    print("to je mi lito!")