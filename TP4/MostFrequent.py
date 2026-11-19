l1 = [2, 7, 5, 6, 7, 1, 6, 2, 1, 7, 6]
result = {}
mostgrand = 0

for i in l1:
    result.update({i: l1.count(i)})

for cle, val in result.items():
    if val > mostgrand:
        mostgrand = cle

print(f'Le chiffre le plus recurant est {mostgrand} apparu {result.get(mostgrand)} fois')