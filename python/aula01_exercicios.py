# =============================================
# Python, Aula 1: exercícios
# =============================================

# Exercício 1: variáveis, conta e f-string (resolvido como exemplo)
produto = "Notebook"
preco = 3500.0
quantidade = 2
total = preco * quantidade
print(f"O pedido de {quantidade} {produto} custou {total} reais")


# Exercício 2: mostre o tipo de cada uma das 3 variáveis do exercício 1
print(type(produto))
print(type(preco))
print(type(quantidade))


# Exercício 3: com a lista abaixo, mostre o total vendido, a quantidade de vendas,
# a maior e a menor venda. Dica: sum(), len(), max() e min()
vendas = [3500, 240, 300, 1200, 400, 3500]
print(f"Total vendido: {sum(vendas)}")
print(f"Quantidade de vendas: {len(vendas)}")
print(f"Maior venda: {max(vendas)}")
print(f"Menor venda: {min(vendas)}")



# Exercício 4: calcule a média das vendas usando sum() e len()
# Deve dar 1523.33...
print(f"Média das vendas: {round(sum(vendas)/len(vendas), 2)}")



# Exercício 5 (desafio): mostre a SEGUNDA e a PENÚLTIMA venda da lista
print(f"Segunda venda: {vendas[1]}")
print(f"Penúltima venda: {vendas[-2]}")