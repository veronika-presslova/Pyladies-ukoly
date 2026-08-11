import random

human = input("kamen, nuzky, papir, ted!: ")
pc = random.choice(["kamen", "nuzky", "papir"])
print(pc)
n = "nuzky"
k = "kamen"
p = "papir"


if human == pc:
    print("plichta")
elif (human == n and pc == k) or (human == k and pc == p) or (human == p and pc == n):
    print("Pocitac vyhral")
elif (human == p and pc == k) or (human == n and pc == p) or (human == k and pc == n):
    print("Vyhral jsi")
else:
    print("no idea, zkus to znovu")