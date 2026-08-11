vek = int(input("Kolik je ti let?: "))

if vek >= 150:
    print("To uz radsi nic.")
elif vek >= 18:
    print("Vino, vodka, cider.")
elif vek >= 1:
    print("Dej si caj nebo vodu.")
elif vek >= 0:
    print("Sunar nebo maminka")

# nenastala ani jedna ze situaci vyse, muselo to byt zaporne cislo
else:
    print("pro navstevniky z budoucnosti bohuzel nemame nic v nabidce")

# porovnej s nasledujicim:
if vek >= 150:
    print("To uz radeji nic.")
if vek >= 18:
    print("Vino, vodka, cider.")
if vek >= 1:
    print("Dej si caj nebo vodu.")
else:
    print("Sunar nebo maminka")

