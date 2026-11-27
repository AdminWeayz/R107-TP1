nMax = 10
v1 = []
v2 = []
total = 0.0

n = int(input("Taille effective des vecteur (entre 1 et 10) : "))
while True:
    if not 1 <= n <= nMax:
        print('La taille doit être comprise entre 1 et nMax')
        n = float(input("Taille effective des vecteur (entre 1 et 10) : "))
    else:
        break
for i in range(n):
    print('Saisie du premier vecteur :')
    nbchoix = int(input(f"v1[{i}] = "))
    v1.append(nbchoix)
for i in range(n):
    print('Saisie du second vecteur :')
    nbchoix = int(input(f"v2[{i}] = "))
    v2.append(nbchoix)

for i in range(n):
    total += v1[i] * v2[i]

print(f'Le produit scalaire de v1 par v2 vaut {total}')