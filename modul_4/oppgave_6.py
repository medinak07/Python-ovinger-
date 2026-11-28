# Innlogging

# Øvingsverdiene som brukeren må skrive inn for å logge inn.
riktig_brukernavn = "Michael"
riktig_passord = "python123"

# input() venter på det brukeren skriver i terminalen og lagrer svaret som tekst.
bruker_navn = input("Brukernavn: ")
passord = input("Passord: ")

# == sammenligner to verdier. and krever at begge sammenligningene er sanne.
# F-strengen setter brukernavnet inn i velkomstmeldingen.
if bruker_navn == riktig_brukernavn and passord == riktig_passord:
    print(f"Velkommen, {bruker_navn}!")

# Denne sjekken skjer bare hvis den første var usann.
# Hvis brukernavnet stemmer her, betyr det at passordet var feil.
elif bruker_navn == riktig_brukernavn:
    print("Feil passord")

# Hvis ingen av sjekkene stemte, er brukernavnet ukjent.
else:
    print("Ukjent bruker.")


# ----Refleksjon-----

# 1. Jeg brukte and fordi både brukernavnet og passordet må stemme
# for å vise velkomstmeldingen. Jeg kunne også brukt en if inni
# en annen if, der jeg sjekker passordet etter brukernavnet. 

# 2. Jeg sjekket begge opplysningene først. Hvis jeg hadde sjekket
# bare brukernavnet først, kunne en bruker med riktig passord fått
# "Feil passord." Python kjører den første grenen som passer. 

# 3. En nettside kan vise "Feil brukernavn eller passord" for å 
# gjøre det vanskeligere å finne ut hvilke brukernavn som finnes.

# 4. Alle fire kombinasjonene hjelper meg å sjekke at programmet 
# gir riktig melding i hvert tilfelle. Et riktig passord sammen
# med feil brukernavn skal for eksempel fortsatt gi "Ukjent bruker."
