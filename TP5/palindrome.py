chaine = input("Entrer un mot ou une phrase : ")

chaine = chaine.lower()

nouvelle_chaine = ""

for i in chaine:
    if i.isalpha():
        nouvelle_chaine = nouvelle_chaine + i

chaine = nouvelle_chaine

if chaine == chaine[::-1]:
    print("C'est un palindrome")
else:
    print("Ce n'est pas un palindrome")