import random

## Fonction generer(nbr, vmin, vmax) pour générer un tableau de 'nbr' valeurs

def generer(nbr, vmin, vmax):
    liste = []
    for i in range(nbr):
        liste.append(random.randint(vmin, vmax))
    return liste

## Fonction combienInferieur(table, vseuil) pour compter le nombre de valeurs

def combienInferieur(tab, vseuil=30):
    inferieur = 0
    for i in tab:
        if i > vseuil:
            inferieur += 1
    return inferieur

## d'un tableau 'table' inférieures à la valeur 'vseuil'

nb = int(input('Combien de nombre souhaitez vous générez : '))
print(f"Générer {nb} nombres entiers entre 0 et 100")
tab = generer(nb, 0, 100)
tab.sort()
print(tab)
choix = input('vous voulez préciser le seuil ? (Oui, Non) : ')
if choix == 'Oui' or choix == 'O':
    choix2 = int(input('Choissiez le seuil : '))
    total = combienInferieur(tab, choix2)
    print(f"Il y en a {total} inférieurs à {choix2}")
else:
    total = combienInferieur(tab)
    print(f"Il y en a {total} inférieurs à 30")