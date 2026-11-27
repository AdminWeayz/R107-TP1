taille = 0
voyelle = 0
wagon = 0

t = input('Entrer une phrase : ')

for i in t:
    taille += 1
    if i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u' or i == 'y':
        voyelle += 1

liste = t.split(' ')
for i in liste:
    mot = i.strip(',.!?').lower()
    if 'wagon' == mot or 'Wagon' == mot:
        wagon += 1

print(f'Il y a {taille} caractères dans la chaine T, {voyelle} voyelle et {wagon} wagon dans la chaine T')