nombreEtudiants = int(input("Donnez le nombre d'etudiants : "))
moyenne = 0.0
notes = []

for i in range(nombreEtudiants):
    nbchoix = float(input(f"Donnez la note du premier étudiant {i+1} : "))
    notes.append(nbchoix)
    moyenne = moyenne + nbchoix

print(f'Moyenne : {moyenne/nombreEtudiants}')

print('Numero étudiant\tNote\tecart à la moyenne')
for i in notes:
    print(f'{notes.index(i)+1}\t{i}\t{(moyenne/nombreEtudiants)-i}')