from aardbei import decoreer

def print_aanbieding () :
    mijn_dictionary = {
    "aardbei" : 3,
    "vanille" : 4,
    "chocolade" : 5
}
    aanbieding = float (mijn_dictionary["aardbei"]) * 0.8
    reclame_tekst = (f"Vandaag in de aanbieding: vanille-ijs, 1 liter - slechts € {aanbieding}")
    reclame_tekst2 = reclame_tekst[: 62]
    reclame_tekst3 = reclame_tekst2.upper()
    reclame_tekst4 = reclame_tekst3.split (" ")
    for el in reclame_tekst4:
        a = el.lower()
        if len(a) >= 5:
            print(a.upper())
        else:
            print (a)
decoreer ("aanbieding")
print_aanbieding ()