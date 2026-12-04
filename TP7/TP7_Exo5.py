from statistics import mean, median, stdev

def calculer_statistiques(dictionnaire:dict, **kwargs:list) -> dict:
    resultat = {}
    dictionnaire.update(kwargs)
    for key, value in dictionnaire.items():
        if type(value) == list:
            resultat[key] = (mean(value), median(value), round(stdev(value), 2))
    return resultat



ventes = {
    'janvier': [120, 140, 160, 180],
    'février': [110, 130, 150, 170],
    'mars': [100, 120, 140, 160],
    'avril': [90, 110, 130, 150]
}

resultat = calculer_statistiques(ventes,
    janvier=[190, 110, 30, 150],
    mai=[200, 220, 240, 260],
    juin=[210, 230, 250, 270],
    mars= [200, 120, 140, 160]
)
print(resultat)