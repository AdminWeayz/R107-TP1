def wh_factorielle(nb:int) -> int:
    i = 1
    total = 1
    while i != nb +1:
        total *= i
        i += 1
        print(f'total temporaire : {total}')
    print(total)

def f_factorielle(nb:int) -> int:
    total = 1
    for i in range(1, nb+1):
        total *= i
        i += 1
        print(f'total temporaire : {total}')
    print(total)

nbchoix = int(input('Choix de nombre : '))
bouclechoix = input('Choix du traitement (w pour while | f pour for : ')
if bouclechoix == "w" or bouclechoix == "W":
    f_factorielle(nbchoix)
elif bouclechoix == "f" or bouclechoix == "F":
    wh_factorielle(nbchoix)
else:
    print('erreur')