# sant eller usant

alder = 19
aldersgrense = 18
navn = "Medina"
antall_studenter = 30

# jeg tror svaret blir True
print(alder > aldersgrense)

# jeg tror svaret blir False
print(alder == 19)

# jeg tror svaret blir True
print(alder != aldersgrense)

# jeg tror svaret blir False
print(alder <= aldersgrense)

# jeg tror svaret blir True 
print(navn == "medina")

# jeg tror svaret blir True
print(antall_studenter >= 30)

# jeg tror svaret blir False
print(alder + 5 > antall_studenter)

# ---Refleksjon---
# 5 og 6 gir ulike svar fordi Python skiller mellom stor M og liten m.
# "Medina" er lik "Medina", men "Medina" er ulik "medina". 

# Jeg bruker = for å gi en variabel en verdi, som i alder = 19.
# Jeg bruker == for å sjekke om to verdier er like. 

# I uttrykk 8 regner Python først ut 19 + 5, som blir 24.
# så sjekker den om 24 er større en 30. Det gir False. 

# True og False kan brukes til å bestemme hva programmet skal gjøre. 
# For eksempel kan et program sjekke om alderen er minst 18.
# Hvis sjekken gir True, kan det vise meldingen "du kan delta". 