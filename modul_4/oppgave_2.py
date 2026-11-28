# gammel nok?

aldersgrense = 18
print("hvor gammel er du?")
alder = int(input("hvor gammel er du? "))
if alder >= aldersgrense:
    print(f"Du er {alder} år, og gammel og gammel nok.")
else:
    print(f"Du er {alder} år, og ikke gammel nok.")

print("takk for at du sjekket!")


# ---Refleksjon---
# 1. Da jeg fjernet inntrykket, fikk jeg IdentationError.
# Da jeg fjernet kolonet etter if, fikk jeg SyntaxError. 
# Kolonet viser at det kommer en kodeblokk. inntrykket viser
# hvilke linjer som hører til den blokken. 

#2. "Takk for at du sjekket!" ble skrevet ut både med 15 og 25. 
# Linjen står uten inntrykk, så den kjøres etter if/else uansett. 
# Hvilken av de to meldingene om alder ble vist. 

#3. alder >= aldersgrense gir True eller False. 
# Hvis svaret er True, kjører python koden under if.
# hvis svaret er False, kjører python koden under else. 


#4. >= er riktig fordi 18-åringer også er gamle nok.
# med > må du være eldre enn 18. Tegnene ligner, 
# og med 17 og 19 får jeg samme svar med begge.
# Når jeg tester med akkurat 18, ser jeg forskjellen. 
