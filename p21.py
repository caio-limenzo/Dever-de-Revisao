presencas = {
    "Segunda":   ["Ana", "Bruno", "Carlos", "Diana"],
    "Terça":     ["Ana", "Carlos", "Diana"],
    "Quarta":    ["Ana", "Bruno", "Carlos", "Diana"],
    "Quinta":    ["Ana", "Carlos"],
    "Sexta":     ["Ana", "Bruno", "Carlos", "Diana"]
}
tododia = set.intersection(*presencas.values())
totalalunos = set.union(*presencas.values())
faltou = totalalunos - tododia

alunospresencas = {aluno: 0 for aluno in totalalunos}
for dia, alunos in presencas.items():
    for aluno in alunos:
        alunospresencas[aluno] += 1

print("Presentes todos os dias:", tododia)
print("Faltaram em pelo menos um dia:", faltou)
print("Número total de presenças por aluno:")
for aluno, total in alunospresencas.items():
    print(f" - {aluno}: {total} presenças")