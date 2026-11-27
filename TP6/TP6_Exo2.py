lst1 = [0, 1, 2]
lst2 = []

def ajouter_elt(lst, elt):
    lst.append(elt)
    return lst

ajouter_elt(lst2, lst1)

print(f'{lst1}, {type(lst1)}, {id(lst1)}')
print(f'{lst2}, {type(lst2)}, {id(lst2)}')

#la liste s'est mit dans la liste