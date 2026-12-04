def traitement_etudiant(chaine:str) -> dict:
    etudiant = {}
    for ligne in chaine.strip().splitlines():
        numero, nom, prenom = ligne.split(';')
        etudiant[numero] = prenom + " " + nom
    return etudiant


chaine_etudiants = """213615200;BESNIER;JEAN 
213565488;DUPOND;MARC 
214665555;DURAND;JULIE"""

resultat = traitement_etudiant(chaine_etudiants)
print(resultat)