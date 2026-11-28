# Skriv ut eller returner? 

def double_print(tall):
    print(tall * 2)

def double_return(tall):
    return tall * 2

# steg 6: return avslutter funksjonen før denne linjen. 
    print("Ferdig!")

#steg 2: Første kall skriver ut 10. Andre kall gir 10 tilbake.
double_print(5)
double_return(5)

#steg 3: a blir None, og b blir 10.
a = double_print(5)
b = double_return(5)
print(a)
print(b)

# steg 4: Bruk tallet funksjonen gir tilbake til å regne videre.
print(double_return(5) + 1)

# steg 5: Det innerste kallet doubler 3 til 6. Det ytterste dobler 6 til 12.
print(double_return(double_return(3)))

# Utvidelse
def regn_areal(lengde, bredde):
    return lengde * bredde


def skriv_areal(lengde, bredde):
    areal = regn_areal(lengde, bredde)
    print(f"Arealet er {areal}.")

skriv_areal(5, 3)
   
