def vendasiradasbizarrasshow():
    vendas = [10, 15, 20, 5, 0, 8,
            12, 18, 25, 7, 14, 22,
            9, 17, 30, 11, 6, 19,
            13, 21]
    total = sum(vendas)
    print(f"O total de vendas nesse mes foi de {total}")
    print(f"O maior numero e o menor numero de vendas respectivamente foi: {max(vendas), min(vendas)}")
    media = total/len(vendas)
    print(f"A media de vendas por dia foi {media}")
    abc = [item for item in vendas if item > media]
    print(f"Os valores acima da media foram de {abc}")
vendasiradasbizarrasshow()