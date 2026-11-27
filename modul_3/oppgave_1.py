navn: str = "Medina"
alder: int = 19
høyde: float = 1.65
er_student: bool = True
hobbyer: tuple[str, ...] = ("lese","gå tur", "væe med venner")

print(f"hei, jeg heter {navn}")
print(f"jeg er {alder} år gammel")
print(f"jeg er {høyde} meter høy")
print("ha det!")

#--refleksjon--
# jeg fikk tre linjer i terminalen fordi jeg hadde tre print()-linjer.
# i F-strengen bytter Python ut (navn) med verdien jeg har gitt variabelen navn. 
# jeg ga også høyde en verdi. for å vise den i terminalen kan jeg bruke print(høyde).