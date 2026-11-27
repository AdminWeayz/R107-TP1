nom_equipement = "SW_01"
debit = 987.654321
nb_paquets = 123456789
taux_perte = 0.03456

print("Equipement : %s" %nom_equipement)
print("Debit : %s.2f" %debit)
print("Nombre de Paquets : %d" %nb_paquets)

print('\nEquiepement : {}' .format(nom_equipement))
print("Débit : {:.2f} Mbits" .format(debit))
print("Nombre de Paquets : {}" .format(nb_paquets))

print(f'\nEquipement : {nom_equipement}')
print(f'Debit : {debit:.2f} Mbits')
print(f'Taux de perte : {taux_perte:.2%}')
print(f'Nombre de Paquets : {nb_paquets}')
print(f'Nombre de Paquets : {nb_paquets:,}')
print(f'Nombre de Paquets : {nb_paquets:_}')
print(f'Nombre de Paquets : *{nb_paquets:>12}*')
print(f'Nombre de Paquets : *{nb_paquets:^12}*')
print(f'Nombre de Paquets : *{nb_paquets:<12}*')
