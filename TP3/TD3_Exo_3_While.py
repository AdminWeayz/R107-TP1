import time

while True :
    nb = int(input('Choisir un nombre positif : '))
    if nb > 0 :
        break

while nb != 0 :
    print(nb)
    nb -= 1
    time.sleep(1)
