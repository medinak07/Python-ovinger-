# Finn feilen 2.0

riktig_svar = "Oslo"
svar = input("Hva er hovedstaden i Norge")

# == sammenligner svarene. Kolonet starter blokken.
if svar == riktig_svar: 
    print("Riktig!")

# Inntrykket gjør at linjen hører til else.
else: 
    print("Feil, svaret var", riktig_svar)

# int() gjør svaret om til et heltall.
alder = int(input("Hvor gammel er du?"))

if alder == 18:
    print("Du er akkurat myndig!")
else: 
    print("Du er ikke 18.")



# 1. Den første if-linjen brukte =, men jeg trengte == for å
# sammenligne svarene. Linjen manglet også kolon. Den første
# print-linjen under else manglet inntrykk. 

# 2. Jeg oppdaget den siste feilen da jeg skrev inn 18 og fikk
# meldingen "Du er ikke 18." input() ga meg teksten "18", og 
# koden sammenlignet den med heltallet 18. Det er lov å sammenligne
# dem med ==, så Python ga False. Jeg brukte int() for å rette det. 

# 3. En synstaksfeil bryter reglene for hvordan koden skal skrives,
# så programmet stopper før det kjører. Med en logisk feil kan 
# programmet kjøre og gi feil resultat. Jeg tror en logisk feil
# kan være farligere fordi den er lettere å overse. 

# 4. Jeg ville testet med 17, 18 og 19. Bare 18 skal gi meldingen
# "Du er akkurat myndig!" Jeg ville også prøvd Oslo og oslo
# for å se at hovedstadsspørsmålet håndterer både riktig og feil svar. 

