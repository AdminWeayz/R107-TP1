def supprimer_accents(texte):
    texte = texte.replace("é", "e")
    texte = texte.replace("è", "e")
    texte = texte.replace("ê", "e")
    texte = texte.replace("ë", "e")
    texte = texte.replace("à", "a")
    texte = texte.replace("â", "a")
    texte = texte.replace("ù", "u")
    texte = texte.replace("û", "u")
    texte = texte.replace("ô", "o")
    texte = texte.replace("î", "i")
    texte = texte.replace("ï", "i")
    texte = texte.replace("ç", "c")
    return texte

def nettoyer_texte(texte):
    texte = texte.lower()
    texte = supprimer_accents(texte)
    nouvellechaine = ''
    for c in texte:
        if c.isalpha():
            nouvellechaine = nouvellechaine + c
    return nouvellechaine

def palindrome(texte):
    texte = nettoyer_texte(texte)
    if texte == texte[::-1]:
        return True
    else:
        return False

phrase = input("Entrez un mot ou une phrase : ")
if palindrome(phrase):
    print("C'est un palindrome")
else:
    print("Ce n'est pas un palindrome")