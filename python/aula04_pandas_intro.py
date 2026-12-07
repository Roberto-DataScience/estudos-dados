# =============================================
# Python, Aula 4: introdução ao pandas
# =============================================
# DataFrame = uma tabela (linhas e colunas), como uma tabela do SQL
# Rodar a partir da raiz do projeto: python python/aula04_pandas_intro.py

import pandas as pd

pedidos = pd.read_csv("dados/technordeste/pedidos.csv")


# Exercício 1: espiar os dados
print("\n--- 5 primeiras linhas ---")
print(pedidos.head())                 # como o LIMIT 5
print("\n--- Formato (linhas, colunas) ---")
print(pedidos.shape)                  # (420, 7)
print("\n--- Informações das colunas ---")
pedidos.info()                        # tipos e valores nulos (todas as colunas: 420 non-null)


# Exercício 2: pedidos por status e porcentagem (P1 do projeto)
print("\n--- Pedidos por status ---")
print(pedidos["status"].value_counts())
print("\n--- Porcentagem por status ---")
print((pedidos["status"].value_counts(normalize=True) * 100).round(2))


# Exercício 3: coluna calculada (calcula para todas as linhas de uma vez, sem for)
pedidos["total"] = pedidos["quantidade"] * pedidos["preco_unitario"]
print("\n--- Com a coluna total ---")
print(pedidos.head())


# Exercício 4: faturamento, número de pedidos e ticket médio dos entregues (P2 do projeto)
# Filtro = o WHERE do SQL
entregues = pedidos[pedidos["status"] == "Entregue"]
print("\n--- Pedidos entregues ---")
print(f"Faturamento: {entregues['total'].sum().round(2)}")
print(f"Número de pedidos: {len(entregues)}")
print(f"Ticket médio: {round(entregues['total'].mean(), 2)}")


# Exercício 5: mediana x média
# Achado: a mediana (319.80) é menos da metade do ticket médio (716.59).
# A maioria dos pedidos é de valor baixo (periféricos, acessórios), e poucos pedidos
# caros (computadores e monitores) puxam a média para cima, como o outlier 100 do exercício 8 de lógica.
# O ticket médio sozinho daria a impressão errada de que o pedido "típico" é de R$ 716.
print(f"Mediana: {entregues['total'].median()}")


# Exercício 6 (desafio): os 5 pedidos de maior valor
# Achado: 2 dos 5 maiores pedidos foram DEVOLVIDOS (ids 70 e 41), somando mais de R$ 10 mil perdidos.
print("\n--- 5 maiores pedidos ---")
maiores = pedidos.sort_values("total", ascending=False).head(5)
print(maiores[["id_pedido", "data_pedido", "total", "status"]])