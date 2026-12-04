def traitement_vente(dictionnaire:dict):
    vente = 0
    meilleurvente = 0
    meilleurvendeur = []
    for cle,valeurs in dictionnaire.items():
        vente += valeurs
        if valeurs > meilleurvente:
            meilleurvente = valeurs
    for key, val in dictionnaire.items():
        if val == meilleurvente:
            meilleurvendeur.append(key)
    return meilleurvente, meilleurvendeur, vente


ventes ={"Dupont":14, "Hervy":19, "Geoffroy":15, "Layec":21, "Michel": 21}

resultat = traitement_vente(ventes)


print(f'On a vendu pour : {resultat[2]}')
if len(resultat[1]) >= 2:
    print(f'Les meilleur vendeurs ont vendu pour {resultat[0]} et ce sont :')
    for i in resultat[1]:
        print(f'- {i}')
else:
    print(f'Le meilleur vendeur est {resultat[1]} et a vendu  {resultat[0]}')
