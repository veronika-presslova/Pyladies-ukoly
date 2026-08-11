stastna = input("jsi stastna?")
bohata = input("jsi bohata?")

print(stastna == "ano", bohata == "ano")

print(stastna == "ano" and bohata == "ano")
print(stastna == "ano" or bohata == "ano")
if stastna == "ano" or stastna == "ne":
    print("platna odpoved")
else:
    print("spatne zadani")