liste = ['a', 450, 3.14, True, "Hello"]

print(liste)
print(liste[2])
print(liste[-2])

liste[3] = False
print(liste.index(450))
print(f'Indice de 450 : {liste.index(450)} ')

print(f'Longueur : {len(liste)}')

liste = [1, 4, 6, 3, 1, 9, 1, 5]

print(liste.count(1))
print(liste.count(4))

liste = [10, 20, 30]

liste.append(40)
print(liste)
liste.extend([50, 60])
print(liste)
liste.insert(2, 25)
print(liste)

liste = [10, 20, 30, 40, 50]
liste.remove(40)
print(liste)
element_supprime = liste.pop(1)
print(liste)
print(element_supprime)

liste.clear()
print(liste)

liste = [10, 20, 30, 40, 50]
if 10 in liste:
    print('ok')

if 15 not in liste:
    print('non')