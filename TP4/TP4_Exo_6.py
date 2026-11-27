tab = [5, 2, 4, 8, 1, 3]
min = tab[0]

for d in range(len(tab)-1):
    min = tab[d]
    indice = d
    for i in range(d+1,len(tab)):
        if tab[i] < min:
            min = tab[i]
            indice = i
            print(min, indice)
    if indice != d:
        tab[d], tab[indice] = tab[indice], tab[d]


    print(tab)

print(tab)