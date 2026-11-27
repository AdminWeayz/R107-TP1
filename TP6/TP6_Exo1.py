l1 = [0]*3
print(l1)

l1[1] += 1

for i in l1:
    print(f'{type(i)}, {id(i)}')

print('\n')
chaine = 'machaine'

for i in chaine:
    print(f'{type(i)}, {id(i)}')

#je remarque que chaque lettre est un id précis