teplota_vody = float(input("Jaká je dnes teplota vody ve stupních Celsius?: "))

if teplota_vody >= 75:
    print("Tak do toho nevlezu, udelame si caj")
elif teplota_vody >= 20:
    print("To se da, jdeme na to")
elif teplota_vody >= 5:
    print("Ani me nehne, tam me nedostanete")
elif teplota_vody <= 1:
    print("Tak to si to jdu hodit rovnou...")
else:
    print("Zkus to znovu")