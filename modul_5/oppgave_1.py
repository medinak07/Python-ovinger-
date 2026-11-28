# Prosedyre

def skriv_meny():
    print("--- Meny ---")
    print("1. Pizza")
    print("2. Burger")
    print("3. Salat")

def skriv_velkomst():
    print("Velkommen!")
    print("Her er dagens meny.")
skriv_velkomst()
skriv_meny()
skriv_meny()
skriv_meny()


# --- Refleksjon ----
# 1. i steg 1 kom det ingen meny i terminalen.
# jeg hadde definert skriv_meny, og print-linjene kjøres ved et kall. 

# 2. Å definere en prosedyre er å gi koden et navn og beskrive
# hva den skal gjøre. Å kalle den med skriv_meny() er å kjøre den. 

# 3. da jeg flyttet kallet over def-linjen, fikk jeg NameError. 
# Python kjører fila ovenfra og ned. Da den kom til kallet,
# hadde den ennå ike kommet til definisjonen av skriv_meny. 

#4. Jeg kan skrive skriv_meny() hver gang jeg trenger menyen. 
# Hvis jeg vil bytte ut Pizza med Taco, trenger jeg bare å endre 
# menyen ett sted. Alle kallene bruker da den oppdaterte menyen. 
