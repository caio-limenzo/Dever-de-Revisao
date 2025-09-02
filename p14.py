def lojinhashow():
    produtos = []
    preços = []
    im = int(input("Quantos produtos foram vendidos hoje?"))
    while range(im):
        produto = input("Qual produto deseja adicionar?").capitalize()
        preço = round(float(input("Qual o preço do produto?")), 2)
        produtos.append(produto)
        preços.append(preço)
        if len(produtos) == im:
            break
    print(produtos, preços)
    total = sum(preços)
    if im == 1:
        print(f"Tem so um produto e preço dele foi {total} reais")
        print(f"De forma IMPRESSIONANTE o menor valor é igual ao maior e foi de {min(preços)}")
    else:    
        print(f"O valor total arrecadado foi de: {total} reais")
        print(f"O menor valor foi: {min(preços)} reais e o maior: {max(preços)} reais")
    sera = input("Verifique se algum produto foi vendido hoje :): ").capitalize()
    if sera in produtos:
        print("SIMSIMSIMSIMSIMSIMSIMSIM")
    else:
        print("Puts nn tinha filhao")
lojinhashow()