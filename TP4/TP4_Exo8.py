profil = {"name": "Harseim", "firstname": "Esteban", "promo": "2026-2027", "group": "RT132"}
binome = {}
print(f'Votre nom est {profil["name"]}, prenom est {profil["firstname"]}, votre promo est {profil["promo"]} et votre groupe est {profil["group"]}')

print('Les clefs du dictionnaires sont !')
for cle in profil.keys():
    print(f'- {cle}')
print('\nLes valeurs du dictionnaire sont :')
for value in profil.values():
    print(f'- {value}')
print('\nLes tuplets du dictionnaire sont : ')
for tuple in profil.items():
    print(f'- {tuple}')