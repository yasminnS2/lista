numeros = [random.randint(1, 100) for _ in range(10)]
print("Lista original:", numeros)
numeros.sort()
print("Ordem crescente:", numeros)
numeros.sort(reverse=True)
print("Ordem decrescente:", numeros)
