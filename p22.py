import math
def viagens():
    todas = []
    for i in range(7):
        km = float(input("Diga as distâncias"))
        todas.append(km)
    soma = sum(todas)
    print(f"O total de foi de {soma} km")
    print(f"A maior distancia foi {max(todas)} e a menor {min(todas)}")
    media = math.ceil(soma / len(todas))
viagens()