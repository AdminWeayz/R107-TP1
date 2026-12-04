def compter_lettre(tab:list):
    compteur = {}
    for i in tab:
        for lettre in i.lower():
            if lettre.isalpha():
                if lettre in compteur:
                    compteur[lettre] += 1
                else:
                    compteur[lettre] = 1
    return compteur

nom = ['Alice', 'Bob', 'Charlie']

resultat = compter_lettre(nom)

print(resultat)