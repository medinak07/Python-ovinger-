# Finn feilen

# regn_pris tar imot antall varer og prisen per vare.
# Kolonet etter def viser at funksjonens kode kommer under. 

def regn_pris(antall, pris_per_stk):
    total = antall * pris_per_stk
    return total  
#gir summen tilbake så vi kan bruke den videre.

# skriv_kvittering tar imot navnet og totalsummen. 
def skriv_kvittering(navn, total):
    print(f"Kvittering for {navn}")
    print(f"Totalt: {total:.2f} kr")  #.2f viser beløpet med to desimaler.

# denne prosedyren skriver ut en takkemelding når den kalles.
def avslutt():
    print("Takk for handelen!")

# regn ut prisen på tre varer og lagre resultatet i pris. 
pris = regn_pris(3, 49.90)

# send navnet og den beregnede prisen inn til kvitteringen. 
skriv_kvittering("Medina", pris)

# utenfor funksjonene heter variabelen pris. 
print(f"Du betalte  {pris:.2f} kr.")

# Parantesene gjør at python kjører avslutt. 
avslutt()


# --- Refleksjon ---
# Den første def-linjen manglet kolon, og den første print-linjen
# i skriv_kvittering manglet innrykk. Begge feilene stoppet programmet.
#
# To feil ble synlige i utskriften. Uten return ville regn_pris
# gitt tilbake None, og kvitteringen i originalkoden ville vist None.
# Med bare avslutt på siste linje ville takkemeldingen uteblitt.
#
# Jeg byttet {total} til {pris} i utskriften utenfor funksjonene.
# total er et lokalt navn inni funksjonene, mens pris er navnet
# jeg brukte til å lagre resultatet utenfor.
#
# print(avslutt) viser en beskrivelse som <function avslutt at ...>.
# Det er fordi avslutt viser til selve funksjonen. avslutt() kaller den.