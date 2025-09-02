def bizarros():
    palestra = ["Ana", "Carlos", "Marina"]
    workshop = ["Carlos", "João", "Ana"]
    mesaredonda = ["Marina", "João", "Paula"]
    spalestra = set(palestra)
    sworkshop = set(workshop)
    smesaredonda = set(mesaredonda)
    aoba = spalestra.intersection(sworkshop)
    aiai = spalestra.union(sworkshop, smesaredonda)
    see = list(aiai)
    print(see)
    print(f"O total de participantes foi {len(see)}")
    print(f"A pessoa que so foi em uma é{smesaredonda - sworkshop - spalestra}")
    print("Ninguem participou em todas as atividades")
bizarros()