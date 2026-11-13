import time

while True :
    nb = int(input('Choisir un nombre positif : '))
    if nb > 0 :
        break

for i in range(nb):
    print(nb)
    nb -= 1
    time.sleep(1)