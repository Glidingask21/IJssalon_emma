def mijn_functie_1 (a):
    b = a ** 2
    return b
print (mijn_functie_1 (5))

def mijn_functie_2 (b,c,bewerking) :
    if bewerking == "+" :
        return b + c
    if bewerking == "-" :
        return b - c
    if bewerking == "x" :
        return b * c
    if bewerking == "/" :
        return b / c
print (mijn_functie_2(12,5,"-"))