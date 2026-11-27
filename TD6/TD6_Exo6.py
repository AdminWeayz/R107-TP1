etudiants = [
 {
  "numero": "e26145",
  "nom": "WEBER",
  "prenom": "Sophie",
  "groupe": "RT13",
  "notes": [13.0, 15.4, 12.7],
  "adresse": {"commune": "Thann", "CP": 68800}
 },
 {
  "numero": "e26218",
  "nom": "BENALI",
  "prenom": "Yanis",
  "groupe": "RT12",
  "notes": [11.4, 9.3, 14.5],
  "adresse": {"commune": "Mulhouse", "CP": 68100}
 },
 {
  "numero": "e26308",
  "nom": "KOLENKO",
  "prenom": "Anna",
  "groupe": "RT11",
  "notes": [18.3, 17.2, 19.2, 16.4],
  "adresse": {"commune": "Colmar", "CP": 68000}
 }
]


for i in etudiants:
    for cle, valeur in i.items():
        if type(valeur) == list:
            print()
            print('Notes : ')
            for d in valeur:
                print(f'\t{d}')
            print()
        elif type(valeur) == dict:
            print('Adresse :')
            for cle1, val1 in valeur.items():
                print(f'\t{cle1}, {val1}')
        else:
            print(f'{cle} : {valeur}')
    print('\n---------------------\n')

