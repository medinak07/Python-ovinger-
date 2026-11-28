# Hvor bor variabelen?

# del 1, snutt 1: melding er lokal i lag_hilsen().
def lag_hilsen():
    melding = "Hei!"
    print(melding)

lag_hilsen()
# print(melding) # Ville gitt NameError utenfor funksjonen.

# Del 1, snutt 2: skriv_by() kan lese by fra resten av fila.
by = "Oslo"

def skriv_by():
    print(f"Jeg bor i {by}.")

skriv_by()

# Del 1; snutt 3: tall inni funksjonen er en lokal parameter.
def double(tall):
    tall = tall * 2
    print(f"Inne: {tall}")

tall = 5
double(tall)
print(f"Ute: {tall}")

# del 2, løsning A: global lar funksjonen endre poeng utenfor. 
poeng = 0

def legg_til_poeng_global():
    global poeng
    poeng += 10

legg_til_poeng_global()
print(f"løsning A: {poeng}")

# Del 2, løsning B: send poeng inn og få den nye summen tilbake.
# Standardverdien 10 gjør at samme funksjon også kan brukes i utvidelsen.

def legg_til_poeng(poeng: int, antall: int = 10) -> int:
    return poeng + antall

poeng = 0
poeng = legg_til_poeng(poeng)
print(f"Løsning B: {poeng} ")

# Utvidelse: fortsett fra 10, legg til 25 og trekk fra 5.
def trekk_fra_poeng(poeng: int, antall: int) -> int:
    return poeng - antall

poeng = legg_til_poeng(poeng, 25)
poeng = trekk_fra_poeng(poeng, 5)
print(f"Etter utvidelsen: {poeng}")

# --- Refleksjon ---
# I snutt 1 lagde jeg melding inne i lag_hilsen().
# Funksjonen skrev ut «Hei!». Jeg lot print(melding) utenfor
# funksjonen stå som kommentar, fordi melding bare finnes inni
# funksjonen. Linjen ville gitt NameError.

# I snutt 2 lagde jeg by utenfor funksjonen. skriv_by() kunne
# lese verdien og skrive ut «Jeg bor i Oslo.»
# I snutt 3 fikk jeg «Inne: 10» og «Ute: 5». Doblingen ga
# den lokale parameteren tall en ny verdi. Utenfor var tall fortsatt 5.

# Å lese by fungerer fordi funksjonen finner verdien utenfor.
# poeng += 10 prøver både å lese og å tilordne poeng. Uten global
# ville Python behandlet poeng som lokal og prøvd å lese den
# før den fikk en verdi. Da ville jeg fått UnboundLocalError.

# Jeg prøvde begge løsningene. Med global endret funksjonen
# poeng direkte. Med parameter og return fikk jeg en ny sum tilbake
# og lagret den med poeng = legg_til_poeng(poeng).
# Jeg ville valgt løsning B fordi jeg kan se hvor summen oppdateres.
# Hvis 20 funksjoner kan endre poeng direkte, blir det vanskeligere
# å finne ut hvilken funksjon som gjorde at summen ble feil.

# I utvidelsen startet jeg på 0, la til 10 og 25, og trakk fra 5.
# Jeg lagret resultatet etter hvert kall og endte med 30 poeng.