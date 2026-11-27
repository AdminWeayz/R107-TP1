notef = {}
globnote = 0.0
diviseurcoef = 0
moyennefinal = 0.0
admis = True

for i in range(5):
    note = input('Veuillez entrer la note du module 1 et le coefficient correspondant : ')
    temp = note.split(' ')
    notef[float(temp[0])] = int(temp[1])

for cle in notef.keys():
    if cle < 8:
        admis = False
    globnote += cle * notef[cle]
    diviseurcoef += notef[cle]

moyennefinal = globnote / diviseurcoef

if admis == False:
    print("L'étudiant n'est pas retenu car il a une note en dessous de 8")
elif admis == True and diviseurcoef < 10:
    print(f"L'étudiant n'est pas retenu car sa moyenne est de {diviseurcoef}")
else:
    print(f"L'étudiant est admis avec une moyenne de {diviseurcoef}")
