def IMpares():
        numeros = []
        pares = []
        impares = []
        
        for i in range(10):
            numero = int(input("Diga 10 numeros: "))
            numeros.append(numero)
        for n in numeros:
            if n % 2 == 0:
                pares.append(n)
            else:
                impares.append(n)
        
        print(f"Esses são os pares: {pares}")
        print(f"Esses são os impares: {impares}")
        print(f"Quantidade de pares: {len(pares)}")
        print(f"Quantidade de impares: {len(impares)}")
IMpares()