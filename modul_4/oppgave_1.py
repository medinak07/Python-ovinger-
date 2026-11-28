navn = input("hva heter du?")
print("hei", navn)
print(f"Hei, {navn}!")

alder = input("Hvor gammel er du?")
print(type(alder))
print(f"Neste år blir du {int(alder) + 1} år gammel.")


# ---- Refleksjon -----
# jeg skrev inn 19, viste type(alder) at alderen var en tekst (str).
# det er fordi input() gir meg tekst, selv når jeg skriver inn et tall.
# jeg fikk TypeError da jeg prøvde +1, fordi python ikke kan legge sammen teksten "19" og heltallet 1.
# med int(alder) gjorde jeg teksten om til et heltall (int). 
# Da kunne Python regne ut 19 + 1, og f-strengen satte 20 inn i setningen. 