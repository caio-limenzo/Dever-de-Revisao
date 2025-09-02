livros = [
    ["Dom Casmurro", "Ana", 5],
    ["1984", "Carlos", 12],
    ["O Hobbit", "Marina", 3],
]

maisq7 = [livro for livro in livros if livro[2] > 7]
print("Livros emprestados ha mais de 7 dias:")
for l in maisq7:
    print(f"- {l[0]} ({l[2]} dias)")

livro_mais_tempo = max(livros, key=lambda x: x[2])
print("Livro emprestado ha mais tempo:")
print(f"- {livro_mais_tempo[0]} ({livro_mais_tempo[2]} dias)")

usuarios = [livro[1] for livro in livros]
print("Usuarios com livros emprestados:")
print(usuarios)

media_dias = sum(livro[2] for livro in livros) / len(livros)
print(f"Media de dias de emprestimo: {media_dias:.2f}")
