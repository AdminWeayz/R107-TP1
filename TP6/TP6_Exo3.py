def ajouter_elt(lst=[0,1,2], elt=3):
    lst.append(elt)
    return lst

def ajouter_carac(ch='abc', elt='d'):
    return ch+elt

lst = ajouter_elt()
jsp = ajouter_carac()

print(f'{lst}, {type(lst)}, {id(lst)}')
print('\n')
print(f'{jsp}, {type(jsp)}, {id(jsp)}')