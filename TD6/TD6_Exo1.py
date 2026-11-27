#data = int(input("Veuillez saisir un entier différent de -1, 0 et 1 : "))
#while (data == -1 or data == 0 or data == 1):
#    data = int(input("L'entier doit être différent de -1, 0 et 1 : "))
#print(f'La valeur saisie est correcte et vaut : {data}')

while True:
    data = int(input("Veuillez saisir un entier différent de -1, 0 et 1 : "))
    if data != -1 and data != 0 and data != 1:
        break