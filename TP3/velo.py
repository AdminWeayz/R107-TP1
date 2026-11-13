prixfinal = 0
tarifdeux = 0
tarifun = 0

while True:
    while True:
        nbdebut = input("Choisissez l'heure où vous souhaitez commencer la location : ")
        try:
            nbdebut = int(nbdebut)
            if nbdebut < 0:
                print('La valeur ne doit pas être negative')
            else:
                break
        except ValueError:
            print('La valeur doit être un chiffre valide')
    while True:
        nbfin = input("Choississez l'heure de fin de location : ")
        try:
            nbfin = int(nbfin)
            if nbfin < 0:
                print('La valeur ne doit pas être negative')
            else:
                break
        except ValueError:
            print('La valeur doit être un chiffre valide')
    if nbdebut > 24 or nbdebut < 0 or nbfin > 24 or nbfin < 0:
        print('Les heures doivent être comprises entre 0 et 24 !')
    elif nbdebut == nbfin:
        print('Attention ! l’heure de fin est identique à l’heure de début.')
    elif nbdebut > nbfin:
        print('Attention ! le début de la location est après la fin ... ')
    else:
        break

nbheureprise = nbfin - nbdebut

for i in range(nbheureprise):
    if 7 <= nbdebut < 17:
        tarifdeux += 1
        prixfinal += 2
    else:
        tarifun += 1
        prixfinal += 1
    nbdebut += 1

print(f'{tarifun}heure(s) au tarif horaire de 1.0euro(s)')
print(f'{tarifdeux}heure(s) au tarif horaire de 2.0euro(s)')
print(f'Le montant total a payer est de {prixfinal}.0euro(s)')