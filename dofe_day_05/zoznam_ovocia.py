ovocie = ['jablko', 'hruška', 'slivka', 'maliny'] #zoznam ovocia

print("Ako prvé kúp " + ovocie[0] + "!") # prva polozka v zozname (spravene tak akoze ze hej kup toto ak oprve a hento neskor :d)
ovocie.append('banán') # vzdy na konci bude pridane toto

for polozka in ovocie:
    print(polozka)

print("Celkovo kúp " + str(len(ovocie)) + " druhov ovocia!") # pocet ovocii v zozname