mijn_dict = {'vis' : 10, 'vlees': 20, 'overig': 15}
totaal = 50
def presenteer(a,totaal):
   for A, B in a.items():
     print (f"{A} : {B} euro")
   uit = []
   uit.append("=" * 26)
   uit.append(f"totaal : {totaal} euro")
   for i in uit:
      print (i)
