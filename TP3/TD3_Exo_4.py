import random


nbchoix = 0
tours = 0
randnb = random.randint(0, 100)

while nbchoix != randnb:
    print(f'\nTours : {tours}')
    nbchoix = int(input("Choisissez un nombre: "))
    if nbchoix > randnb:
        print('Plus petit')
        tours += 1
    else:
        print("Plus grand")
        tours += 1

print('Gagné')