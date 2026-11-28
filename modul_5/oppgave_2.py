# Parametere og argumenter

# steg 1: kall prosedyren med tre ulike navn.
def hilsen(navn):
    print(f"Hei, {navn}!")

hilsen("Medina")
hilsen("Sarah")
hilsen("Leon")

# steg 2: send inn navnet brukeren skriver i terminalen.
brukerens_navn = input("Hva heter du?")
hilsen(brukerens_navn)

# steg 3: Utvid prosedyren til å ta imot navn og alder.
def hilsen(navn, alder):
    print(f"Hei, {navn}! Du er {alder} år.")

hilsen("Medina", 19)

# steg 4: Jeg forventer at navn og alder bytter plass i utskriften.
hilsen(19, "Medina")

# steg 5: Fjern # foran kallet for å se TypeError fordi alder mangler.
# Sett # tilbake etter testen, slik at de neste stegene kan kjøre. 
# hilsen("Medina")

# steg 6: jeg forventer riktig hilsen fordi argumentene er navngitt.
hilsen(alder=19, navn="Medina")

# utvidelse: Oslo brukes hvis kallet ikke oppgir en by.
def hilsen(navn, alder, by="Oslo"):
    print(f"Hei, {navn}! Du er {alder} år og bor i {by}.")

hilsen("Medina", 19)
hilsen("Medina", 19, "Bergen")
