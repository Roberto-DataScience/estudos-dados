# =============================================
# Python, Aula 5: groupby (GROUP BY) e merge (JOIN) no pandas
# =============================================
# groupby: df.groupby("coluna")["valor"].sum()          -> GROUP BY coluna com SUM
# agg:     várias agregações de uma vez, com nomes:     .agg(nome=("coluna", "função"))
# merge:   pd.merge(tabela1, tabela2, on="chave", how="inner" ou "left")  -> JOIN / LEFT JOIN
# isin:    df["col"].isin(lista)  -> IN   |   ~df["col"].isin(lista) -> NOT IN (o ~ inverte)
# Rodar a partir da raiz do projeto: python python/aula05_groupby_merge.py

import pandas as pd

pedidos = pd.read_csv("dados/technordeste/pedidos.csv")
produtos = pd.read_csv("dados/technordeste/produtos.csv")
clientes = pd.read_csv("dados/technordeste/clientes.csv")

pedidos["total"] = pedidos["quantidade"] * pedidos["preco_unitario"]
entregues = pedidos[pedidos["status"] == "Entregue"].copy()   # .copy() evita avisos ao criar colunas


# Exercício 1 (P3): faturamento, pedidos e ticket médio por mês
# .str[:7] pega os 7 primeiros caracteres do texto, como o substr(data_pedido, 1, 7) do SQL
entregues["mes"] = entregues["data_pedido"].str[:7]
por_mes = entregues.groupby("mes").agg(
    unidades=("quantidade", "sum"),
    faturamento=("total", "sum"),
    qtd_pedidos=("id_pedido", "count"),
    ticket_medio=("total", "mean"),
    mediana=("total", "median"),          # bônus que o SQLite não tem!
).round(2)
print("\n--- P3: vendas por mês ---")
print(por_mes)


# Exercício 2 (P5): faturamento, lucro e margem por categoria
# merge = JOIN: junta cada pedido com os dados do seu produto pela coluna id_produto
entregues_prod = pd.merge(entregues, produtos, on="id_produto", how="inner")
entregues_prod["lucro"] = entregues_prod["quantidade"] * (entregues_prod["preco_unitario"] - entregues_prod["custo"])
por_categoria = entregues_prod.groupby("categoria").agg(
    faturamento=("total", "sum"),
    lucro=("lucro", "sum"),
)
# no pandas, uma coluna nova pode usar as colunas já calculadas (no SQL era preciso repetir as contas)
por_categoria["margem"] = por_categoria["lucro"] / por_categoria["faturamento"] * 100
print("\n--- P5: faturamento, lucro e margem por categoria ---")
print(por_categoria.round(2).sort_values("faturamento", ascending=False))


# Exercício 3 (P6): taxa de cancelamento por produto (TODOS os pedidos)
# Truque: (status == "Cancelado") vira True/False; a MÉDIA de True/False é a proporção de True
pedidos_prod = pd.merge(pedidos, produtos, on="id_produto", how="inner")
pedidos_prod["cancelado"] = pedidos_prod["status"] == "Cancelado"
cancelamento = pedidos_prod.groupby("nome_produto").agg(
    total_pedidos=("id_pedido", "count"),
    cancelados=("cancelado", "sum"),
    taxa_cancelamento=("cancelado", "mean"),
)
cancelamento["taxa_cancelamento"] = (cancelamento["taxa_cancelamento"] * 100).round(2)
print("\n--- P6: taxa de cancelamento por produto (top 5) ---")
print(cancelamento.sort_values("taxa_cancelamento", ascending=False).head(5))


# Exercício 4 (P7): faturamento e clientes diferentes por estado
# nunique = COUNT(DISTINCT ...)
entregues_cli = pd.merge(entregues, clientes, on="id_cliente", how="inner")
por_estado = entregues_cli.groupby("estado").agg(
    faturamento=("total", "sum"),
    qtd_clientes=("id_cliente", "nunique"),
).sort_values("faturamento", ascending=False)
print("\n--- P7: faturamento por estado ---")
print(por_estado.round(2))

# Exercício 4.5 (P8): ticket médio por canal 
entregues_cli = pd.merge(entregues, clientes, on="id_cliente", how="inner")
por_canal = entregues_cli.groupby("canal").agg(
    faturamento=("total", "sum"),
    qtd_pedidos=("id_pedido", "count"),
    ticket_medio=("total", "mean"),
    qtd_clientes=("id_cliente", "nunique"),
).sort_values("ticket_medio", ascending=False)
print("\n--- P8: ticket médio por canal ---")
print(por_canal.round(2))


# Exercício 5 (P9): clientes cadastrados que nunca fizeram pedido
# ~ ... .isin(...) = NOT IN
sem_pedido = clientes[~clientes["id_cliente"].isin(pedidos["id_cliente"])]
print(f"\n--- P9: {len(sem_pedido)} clientes nunca fizeram pedido ---")
print(sem_pedido[["nome", "cidade", "canal"]])


# Exercício 6 (desafio, P10): classificação VIP / Regular / Ocasional
# pd.cut divide valores em faixas, como um CASE WHEN de intervalos
# right=False: cada faixa inclui o limite de baixo e exclui o de cima ([0, 2000), [2000, 10000), [10000, inf))
gasto_cliente = entregues.groupby("id_cliente")["total"].sum().reset_index(name="total_gasto")
gasto_cliente["classificacao"] = pd.cut(
    gasto_cliente["total_gasto"],
    bins=[0, 2000, 10000, float("inf")],
    labels=["Ocasional", "Regular", "VIP"],
    right=False,
)
resumo = gasto_cliente.groupby("classificacao", observed=True).agg(
    qtd_clientes=("id_cliente", "count"),
    faturamento=("total_gasto", "sum"),
)
resumo["percentual"] = (resumo["faturamento"] / resumo["faturamento"].sum() * 100).round(2)
print("\n--- P10: classificação dos clientes ---")
print(resumo.round(2).sort_values("faturamento", ascending=False))