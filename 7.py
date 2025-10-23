produtos = ["Macarrão", "Waffle", "Ketchup", "Leite", "Nutella"]
precos = [5.99, 7.50, 4.20, 6.80, 3.40]
for i in range(len(produtos)):
    print(f"Produto: {produtos[i]} - Preço: R${precos[i]:.2f}")
