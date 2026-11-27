# Poengteller

poeng = 0

# jeg tror poeng blir 10
poeng += 10
print(poeng)
poeng = 10
# jeg tror poeng blir 35
poeng += 25
print(poeng)

poeng = 35
# jeg tror poeng blir 30
poeng -= 5
print(poeng)

poeng = 30
# jeg tror poeng blir 60
poeng *= 2
print(poeng)

poeng = 60
# jeg tror poeng blir 30
poeng /= 2
print(poeng)

# ----Refleksjon----
# jeg gjettet riktig på på steg 1
# i steg 1 trodde jeg at poeng skulle bli 100, men det ble 10.
# det jeg tenkte da jeg først gjettet 0 var at det skulle plusse på seg ekstra null når jeg la på 10.
#
# i siste steg gikk poeng fra heltall (int) til flyttall (float).
# da jeg byttet ut poeng += 10 med poeng = poeng + 10,
# fikk jeg samme resultat. += er kortere og viser at jeg 
# legger til 10 i verdien poeng allerede har. 
