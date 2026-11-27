payetotale = 0

while True:
    heures = input("Entrer le nombres d'heures : ")
    try:
        heures = float(heures)
        break
    except ValueError:
        print("Erreur la valeur n'est pas un nombre")
while True:
    salaireparheure = input('Entrer votre salaire par heures : ')
    try:
        salaireparheure = float(salaireparheure)
        break
    except ValueError:
        print("Erreur la valeur n'est pas un nombre")

if heures <= 160:
    payetotale = salaireparheure * heures
else:
    if heures <= 200:
        payetotale = salaireparheure * 160 + (salaireparheure * 1.25) * (heures - 160)
    else:
        payetotale = salaireparheure * 160 + (salaireparheure * 1.25) * (200 - 160) + (salaireparheure * 1.50) * (heures - 200)

print(f'Votre salaire est de {payetotale}€')