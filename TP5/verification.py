from os.path import isfile, getmtime, getsize
import datetime

choix1 = input("Entrer le nom d'un premier fichier : ")
choix2 = input("Entrer le nom d'un dexuième fichier : ")

if isfile(choix1) == False or isfile(choix2) == False:
    print("L'un des fichier n'est pas trouvé")
else:
    datefich1 = datetime.datetime.fromtimestamp(getmtime(choix1))
    datefich2 = datetime.datetime.fromtimestamp(getmtime(choix2))
    taillefich1 = getsize(choix1)
    taillefich2 = getsize(choix2)
    print(f'{choix1} fait {taillefich1} octets')
    print(f'{choix2} fait {taillefich2} octets')
    if datefich1 < datefich2:
        print(f'{choix1} est le plus récent')
    else:
        print(f'{choix2} est le plus récent')
