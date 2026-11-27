dico = {'cle1': 10, 'cle2': 20, 'cle3': 30, 'cle4': 40, 'cle5': 50}

#clés
for cle in dico.keys():
    print(cle)

#valeurs
for valeur in dico.values():
    print(valeur)

#clé et valeurs
for cle, val in dico.items():
    print(cle, val)

# Enumeration
for i, (cle, valeur) in enumerate(dico.items()):
    print(i, cle, valeur)

