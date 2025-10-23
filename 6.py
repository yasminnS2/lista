notas = []
for i in range(5):
    nota = float(input(f"Digite a {i+1}ª nota: "))
    notas.append(nota)
media = sum(notas) / len(notas)
acima_media = 0
for nota in notas:
    if nota > media:
        acima_media += 1
print(f"\nNotas digitadas: {notas}")
print(f"Média das notas: {media:.2f}")
print(f"Quantidade de notas acima da média: {acima_media}")

