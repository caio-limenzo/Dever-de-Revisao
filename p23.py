def mercadin():
    produtos = [
        ["Arroz", 10, 5.50],
        ["Feijao", 3, 7.20],
        ["Macarrao", 8, 4.00],
        ["Oleo", 2, 6.30],
        ["Açucar", 12, 3.80]
    ]
    maximos = []
    for nome, quantidade, preco in produtos:
            total = quantidade * preco
            maximos.append(total)
            print(f"{nome}: {quantidade} unidades × R${preco:.2f} = R${total:.2f}")
    print(round(sum(maximos)))
    print(max(maximos))
    abaixod5 = [nome for nome, qtd, _ in produtos if qtd < 5]
    print("Produtos com estoque abaixo de 5:", abaixod5)
    
    busca = input("Digite o nome do produto que deseja buscar: ").capitalize()
    encontrado = None
    for nome, qtd, preco in produtos:
        if nome == busca:
            encontrado = [nome, qtd, preco]
            break

    if encontrado:
        print(f"Produto encontrado: {encontrado[0]} | Quantidade: {encontrado[1]} | Preço: R${encontrado[2]:.2f}")
    else:
        print("Produto não encontrado")
mercadin()