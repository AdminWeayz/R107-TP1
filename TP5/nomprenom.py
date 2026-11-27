nom1 = input('Entrez le premier nom : ')
prenom1 = input('Entrez le premier prenom : ')
nom2 = input('Entrez le second nom : ')
prenom2 = input('Entrez le second prenom : ')

if nom1 > nom2:
    print(f'{prenom1.capitalize()} {nom1.upper()}')
    print(f'{prenom2.capitalize()} {nom2.upper()}')
else:
    print(f'{prenom2.capitalize()} {nom2.upper()}')
    print(f'{prenom1.capitalize()} {nom1.upper()}')