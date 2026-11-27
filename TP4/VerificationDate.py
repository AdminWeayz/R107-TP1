date = input("Veuillez saisir une date (jjmmaaaa)) : ")

if len(date) != 8 or not date.isdigit():
    print("Mauvais format")
    print("Veuillez saisir une date (jjmmaaaa)) : ")
else:
    jour = int(date[0:2])
    mois = int(date[2:4])
    annee = int(date[4:8])
    if annee <= 0:
        print("Lannée doit etre supérieure à 0")
    else:
        if (annee % 4 == 0 and annee % 100 != 0) or (annee % 400 == 0):
            bissextile = True
        else:
            bissextile = False
        if mois < 1 or mois > 12:
            print("Le mois doit etre compris entre 01 et 12")
        else:
            if mois == 2:
                if bissextile:
                    nb_jours = 29
                else:
                    nb_jours = 28
            elif mois == 4 or mois == 6 or mois == 9 or mois == 11:
                nb_jours = 30
            else:
                nb_jours = 31
            if jour < 1 or jour > nb_jours:
                print("Le jour n'existe pas dans ce mois")
            else:
                print("La date est valide !")
