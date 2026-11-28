# gammel kode i ny drakt

# del 1: karakterkalkulator

def finn_karakter(poeng: int) -> str:
    if poeng >= 90:
        return "A"
    elif poeng >= 80:
        return "B"
    elif poeng >= 60:
        return "C"
    elif poeng >= 50:
        return "D"
    elif poeng >= 40:
        return "E"
    else:
        return "F"

def skriv_resultat(navn: str, karakter: str) -> None:
    print(f"Hei, {navn}! Du fikk karakteren {karakter}.")

navn = input("Hva heter du?")
poeng = int(input("Hvor mange poeng fikk du (0-100)?"))
karakter = finn_karakter(poeng)
skriv_resultat(navn, karakter)

# del 2: Typehint beskriver hvilke typer funksjonen forventer. 
def double(tall: int) -> int:
    return tall * 2

# jeg forventer 55 fordi python gjentar teksten "5" to ganger. 
print(double("5"))
