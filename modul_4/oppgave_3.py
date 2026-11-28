# Karakterkalkulator

poeng = int(input("Hvor mange poeng fikk du?"))

if poeng >= 90:
    print("A")

elif poeng >= 80:
    print("B")

elif poeng >= 60:
    print("C")

elif poeng >= 50: 
    print("D")

elif poeng >= 40:
    print("E")

else: 
    print("F")


# ---- Refleksjon ----
# Steg 4: Da jeg sjekket E først, ga 95 poeng karakteren E.
# Det skjedde fordi 95 >= 40 er sant. Python kjører den
# første grenen som passer og hopper over resten av kjeden. 

# Steg 5: Da jeg brukte flere if-setninger, fikk jeg A, B, C, D og E.
# Hver if sjekkes for seg, og 95 er høyere enn alle fem grensene. 
# Med if og elif får jeg en karakter fordi bare den første
# grenen som passer, blir kjørt.

