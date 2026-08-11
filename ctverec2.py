# obvod a obsah ctverce
# stranu zada uzivatel

# strana ctverce v cm
strana = float(input("zadej stranu ctverce v cm: "))

if strana > 0:
    obsah = strana * strana
    obvod = 4 * strana
    print("obsah ctverce se stranou", strana, "je", obsah)
    print("obvod ctverce se stranou", strana, "je", obvod)
else:
    print("to neni strana ctverce.")
