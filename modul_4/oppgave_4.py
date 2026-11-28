# Del 1: Forutsi

alder = 25
er_student = True
har_medlemskort = False

# 1. Jeg tror svaret blir False. 
print(alder < 12 or alder > 67)

# 2. Jeg tror svaret blir True. 
print(er_student and alder < 30)

# 3. Jeg tror svaret blir True. 
print(not har_medlemskort)

# 4. Jeg tror svaret blir både false og true.
print(er_student and har_medlemskort)

# 5. Jeg tror svaret blir False. 
print(not er_student or alder < 30)


# Del 2: Billettluka

alder = int(input("Hvor gammel er du: "))
er_student = input("Er du student? (ja/nei): ").strip().lower() == "ja"

if alder < 12 or alder > 67:
    pris = 0

elif er_student and alder < 30:
    pris = 50

else: 
    pris = 120

print(f"Billetten koster {pris} kr.")



#--- Refleksjon---

# and betyr at begge vilkårene må stemme. For å få studentpris
# må personen være student og være under 30.
# or betyr at minst ett vilkår må stemme. For å få gratisbillett
# holder det å være under 12 eller over 67.

# En student på 35 år betaler 120 kr. Personen er student,
# men 35 < 30 er False, så hele sjekken med and blir False. 

# not snur en sannhetsverdi. True blir False, og False blir True. 
# Jeg kan for eksempel skrive er_student == False
# for å sjekke det samme som not er_student.

# En student på 70 år får gratisbillett fordi 70 > 67 er True.
# Rekkefølgen spiller ingen rolle akkurat for denne personen,
# fordi studentprisen også krever at personen er under 30. 


