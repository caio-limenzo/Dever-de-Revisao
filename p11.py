
def tempschecador():
    temps = []
    while True:
        entrada = int(input("Digite as temperaturas dos últimos 7 dias: "))
        temps.append(entrada)
        if len(temps) == 7:
            break
    print(temps)


    media = round(sum(temps)/len(temps))
    print(f"O valor médio das temperaturas é de {media}°")

    print(f"O maior valor foi de {max(temps, key=int)}° e o menor, {min(temps,key=int)}°.")

    print("As temperaturas acima da média são:")
    for i in temps:
        if i>media:
            print(i)
tempschecador()