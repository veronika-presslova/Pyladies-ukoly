# chci spocitat obvod a obsah ctverce, pricemz obvod je strana *4 a obsah je strana * strana
strana = 38
print("obvod ctverce se stranou", strana, "cm je", strana * 4, "cm")
print("obsah ctverce se stranou", strana, "cm je", strana * strana, "cm2")

#chce spocitat obvod a obsah obdelníku
# strana a je 38, strana b je 64
stranaA = 38
stranaB = 64
print("obvod obdelníku se stranou A", stranaA, "cm a stranou B", stranaB, "cm je", stranaA * 2 + stranaB * 2, "cm")
print("obsah obdelníku se stranou A", stranaA, "cm a stranou B", stranaB, "cm je", stranaA * stranaB, "cm2")


# ted chci spocitat obvod a obsah trojuhelniku
# obvod spocitam strana a + strana b +strana c
stranaA = 10
stranaB = 13
stranaC = 13
vyska = 12
print("obvod trojuhelniku se stranou A", stranaA, "cm, stranou B", stranaB, "cm a stranou C", stranaC, "cm je", stranaA + stranaB + stranaC, "cm"
      )
print("vyska trojuhelniku se stranou A", stranaA, "cm, stranou B", stranaB, "cm a stranou C je", vyska, "cm" )
print("obsah trojuhelniku se stranou A", stranaA, "cm, stranou B", stranaB, "cm, stranou C a vyskou", vyska, "cm je", (stranaA * vyska) / 2, "cm2" )

# a ted hlavni chod! Obvod a obsah kruhu!
polomer = 13
pi = 3.14159
print("Obvod kruhu o polomeru", polomer, "cm je", 2 * pi * polomer, "cm")
print("obsah kruhu o polomeru", polomer, "cm je", pi * (polomer ** 2), "cm2")

# chci si zkusit funkci a promennou zaroven aby mi uzivatel sdelil delku strany ctverce a python pak spocital obvod a obsah

strana = float(input("Rekni mi delku strany ctverce v centimetrech: "))
cislo_je_spravne = strana > 0
if cislo_je_spravne:
      print("Obvod ctverce s delkou strany", strana, "cm je", 4 * strana, "cm")
      print("Obsah ctverce s delkou strany", strana, "cm je", strana ** 2, "cm2")
else:
      print("strana musi byt kladna, jinak z toho nebude ctverec!")
