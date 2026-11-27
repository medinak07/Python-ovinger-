brus = 24.90
smørbrød = 45
banan = 8.50

totalsum = brus + smørbrød + banan
sum_med_mva = totalsum * 1.25
pris_per_person = sum_med_mva / 4
prisforskjell = max(brus, smørbrød, banan) - min(brus, smørbrød, banan)


print(f"Totalsum: {totalsum: .2f} kr")
print(f"Totalsum med 25 % mva: {sum_med_mva: .2f} kr")
print(f"pris per person: {pris_per_person:.2f} kr")
print(f"Prisforskjell: {prisforskjell: .2f} kr")


# ---Refleksjon--- 
# smørdbrød + brus gir en float fordi du legger sammen et heltall (int) og et desimaltall (float).
# du kan sjekke det med print(ype(smørbrød + brus)).
# pris_per_person blir også en float. I Python gir / et flyttall når du deler vanlige heltall eller desimaltall.
# hvis brusprisen endrer seg, trenger du bare å oppdatere brus øverst. 
# når du kjører programmet igjen, bruker alle utregningene den nye prisen.

# her deler jeg summen med mva på fire, siden oppgaven spør om å dele regningen. 
# max() finner den høyeste prisen, og min() finner den laveste.
# :.2f viser beløpet med to desimaler. 
