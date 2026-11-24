from algemene_functies import mijn_functie_2
def mijn_functie_2 (b,c,bewerking) :
    if bewerking == "+" :
        return b + c
    if bewerking == "-" :
        return b - c
    if bewerking == "x" :
        return b * c
    if bewerking == "/" :
        return b / c
def aanbieding_1(smaak, prijs, korting) :
    A = f"Vandaag in de aanbieding: emmertje ijs (1 liter) in de smaak {smaak}, van {prijs} voor {korting}."
    return A
print (aanbieding_1("aardbei", "4 euro", "3,60 euro"))
A = 220 + 430 + 125 + 160 + 205 + 90 + 345
B = 0.09
C = A * B
def inkomsten_totaal(totaal, bedrag) :
   global A
   global B
   global C
   return f"Het totaal van alle inkomsten van deze week is {totaal} euro, waarover {bedrag} euro btw betaald dient te worden."
print (inkomsten_totaal(A,C))
D = [220, 430, 125, 160, 205, 90, 345]
def laag_en_hoog(mijn_lijst) :
    global D
    laagste = min(mijn_lijst)
    hoogste = max(mijn_lijst)
    return laagste, hoogste 
lijst = list (laag_en_hoog(D))
print (lijst)
def gemiddelde(mijn_lijst) :
    E = sum(D) / len(D)
    return f"De gemiddelde inkomsten deze week zijn {E} euro."
print (gemiddelde(D))
F = [10, 5, 3, 2, 1, 2, 9]
def meervoudig(invoer_lijst) :
    global F
    return laag_en_hoog(F)
lijst_2 = list (meervoudig(F))
print (lijst_2)
def combinatie(invoer_lijst2) :
    korte_lijst = laag_en_hoog(invoer_lijst2)
    uitvoer = mijn_functie_2(korte_lijst[0], korte_lijst[1], "+")
    return uitvoer
print (combinatie(F))