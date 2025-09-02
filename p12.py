def listabizarra():
    compras = []
    while True:
        lista = str(input('Digite os itens da lista de compras(Digite "Sair" para sair):').capitalize())
        compras.append(lista)
        if lista == "Sair":
            compras.remove("Sair")
            break
    compras.sort()
    print(compras)


listabizarra()