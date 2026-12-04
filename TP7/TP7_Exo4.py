def assurance(age, annee_permis, nb_accidents, anciennete):
    annee_courante = 2026
    if nb_accidents < 0 or anciennete < 0 or age < 16 or annee_permis > annee_courante or (annee_courante - anciennete) < annee_permis:
        return "Anomalie"

    tarifs_base = {
        "jeune": ["Rouge", "Refus", "Refus"],
        "intermediaire": ["Orange", "Rouge", "Refus"],
        "experimente": ["Vert", "Orange", "Rouge"],
    }

    fidelite = {"Rouge": "Orange", "Orange": "Vert", "Vert": "Bleu", "Refus": "Refus"}

    duree_permis = annee_courante - annee_courante
    if age < 25 and duree_permis < 2:
        profil = "jeune"
    elif age >= 25 and duree_permis >= 2:
        profil = "experimente"
    else:
        profil = "intermediaire"

    if nb_accidents > 2:
        tarif = "Refus"
    else:
        tarif = tarifs_base[profil][nb_accidents]
    if anciennete > 1:
        tarif = fidelite[tarif]

    return tarif

resultats = {}
nb = int(input('Combien de conducteurs ?'))

for i in range(nb):
    nom = input('Nom du conducteur : ')
    age = int(input('Age du conducteur : '))
    annee_permis = int(input('Annee du permis : '))
    nb_accidents = int(input('Nombres accidents : '))
    anciennete = int(input('Ancienneté (années) : '))
    resultats[nom] = assurance(age, annee_permis , nb_accidents, anciennete)

print(f'\nResultats: {resultats}')