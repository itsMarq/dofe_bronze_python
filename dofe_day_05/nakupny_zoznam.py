zoznam = []

while True:
    polozka = input('Pridaj položky do nákupného zoznamu, pre jeho vypísanie napíš "koniec"! ')
    if polozka == 'koniec':
        break
    zoznam.append(polozka)

print('Nákupný zoznam:')
for polozka in zoznam:
    print('-', polozka)