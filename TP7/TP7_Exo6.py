def scrabble_score(mot:str) -> int:
    vaut1 = ['a', 'e', 'i', 'n', 'o', 'r', 's', 't', 'u']
    vaut2 = ['d', 'g', 'm']
    vaut3 = ['b', 'c', 'p']
    vaut4 = ['f', 'h', 'v']
    vaut8= ['j', 'q']
    vaut10 = ['k', 'w', 'x', 'z', 'y']
    score = 0
    if len(mot) == 0 or mot.isalpha() == False:
        return score
    else:
        mot = mot.lower()
        for i in mot:
            if i in vaut1:
                score += 1
            elif i in vaut2:
                score += 2
            elif i in vaut3:
                score += 3
            elif i in vaut4:
                score += 4
            elif i in vaut8:
                score += 8
            else:
                score += 10
    return score

print(scrabble_score(' '))