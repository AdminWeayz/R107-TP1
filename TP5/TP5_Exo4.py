billet100 = 0
billet50 = 0
billet10 = 0
piece2 = 0
piece1 = 0

while True:
    argent = input('Entrer la somme de monnaie : ')
    try:
        argent = int(argent)
        break
    except ValueError:
        print("Erreur la valeur n'est pas un nombre")

sommedebase = argent

billet100 = argent // 100
argent %= 100
billet50 = argent // 50
argent %= 50
billet10 = argent // 10
argent %= 10
piece2 = argent // 2
argent %= 2
piece1 = argent // 1

print(f"{sommedebase}€, c'est donc {billet100} billets de 100, {billet50} billets de 50, {billet10} billets de 10, {piece2} pieces de 2, {piece1} pieces de 1")