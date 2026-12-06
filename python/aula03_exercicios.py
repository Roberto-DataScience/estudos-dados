# =============================================
# Python, Aula 3: dicionários, funções e list comprehension
# =============================================
# Dicionário: guarda pares chave: valor, entre chaves { }. Acessa pelo NOME da chave.
# Lista de dicionários: cada dicionário é uma "linha" e cada chave é uma "coluna"
#   -> é exatamente como uma tabela do SQL (e é a base do pandas!)
# Função: bloco de código com nome, que recebe valores (parâmetros) e devolve um resultado (return)
# List comprehension: cria uma lista nova numa linha só: [expressão for item in lista if condição]


# Exemplo 1: dicionário
cliente = {"nome": "Ana", "cidade": "Salvador", "idade": 34}
print(cliente["nome"])          # Ana
cliente["canal"] = "Instagram"  # cria uma chave nova
cliente["idade"] = 35           # altera um valor existente
for chave, valor in cliente.items():
    print(f"{chave}: {valor}")


# Exemplo 2: função
def calcular_total(quantidade, preco):
    """Devolve o valor total de uma venda."""
    return quantidade * preco

print(calcular_total(3, 80))    # 240


# Exemplo 3: list comprehension
numeros = [1, 2, 3, 4, 5]
dobros = [n * 2 for n in numeros]            # [2, 4, 6, 8, 10]
pares = [n for n in numeros if n % 2 == 0]   # [2, 4]
print(dobros, pares)


# =============================================
# A tabela de vendas das primeiras aulas de SQL, agora em Python
# =============================================
vendas = [
    {"cliente": "Ana",   "cidade": "Salvador",  "produto": "Notebook", "quantidade": 1, "preco": 3500},
    {"cliente": "Bruno", "cidade": "Recife",    "produto": "Mouse",    "quantidade": 3, "preco": 80},
    {"cliente": "Carla", "cidade": "Salvador",  "produto": "Teclado",  "quantidade": 2, "preco": 150},
    {"cliente": "Ana",   "cidade": "Salvador",  "produto": "Monitor",  "quantidade": 1, "preco": 1200},
    {"cliente": "Diego", "cidade": "Fortaleza", "produto": "Mouse",    "quantidade": 5, "preco": 80},
    {"cliente": "Bruno", "cidade": "Recife",    "produto": "Notebook", "quantidade": 1, "preco": 3500},
]


# =============================================
# Exercícios
# =============================================

# Exercício 1: faturamento total da loja (SQL: SELECT SUM(quantidade * preco) FROM vendas)
# Resultado: 9140
faturamento = 0
for venda in vendas:
    faturamento += calcular_total(venda["quantidade"], venda["preco"])
print(f"Faturamento total: {faturamento}")


# Exercício 2: função que calcula o ticket médio de uma lista de vendas
# Resultado: 1523.33
def ticket_medio(lista_vendas):
    """Devolve o faturamento dividido pelo número de vendas, com 2 casas decimais."""
    total = sum(calcular_total(v["quantidade"], v["preco"]) for v in lista_vendas)
    return round(total / len(lista_vendas), 2)

print(f"Ticket médio: {ticket_medio(vendas)}")


# Exercício 3: faturamento por cidade, usando um dicionário como acumulador
# É o GROUP BY cidade do SQL feito "na mão". Resultado: Salvador 5000, Recife 3740, Fortaleza 400
faturamento_cidade = {}
for venda in vendas:
    cidade = venda["cidade"]
    total = calcular_total(venda["quantidade"], venda["preco"])
    # .get(chave, 0) devolve o valor da chave, ou 0 se ela ainda não existir
    faturamento_cidade[cidade] = faturamento_cidade.get(cidade, 0) + total
for cidade, total in faturamento_cidade.items():
    print(f"{cidade}: {total}")


# Exercício 4: clientes (sem repetição) que compraram em Salvador, com list comprehension
# SQL: SELECT DISTINCT cliente FROM vendas WHERE cidade = 'Salvador'. Resultado: ['Ana', 'Carla']
# set() remove repetições (como o DISTINCT) e sorted() coloca em ordem alfabética
clientes_salvador = sorted(set([v["cliente"] for v in vendas if v["cidade"] == "Salvador"]))
print(f"Clientes de Salvador: {clientes_salvador}")


# Exercício 5 (desafio): função que devolve um resumo de um cliente (compras e total gasto)
# É o GROUP BY cliente com COUNT(*) e SUM. Resultado: Ana 2 compras / 4700, Bruno 2 / 3740...
def resumo_cliente(nome, lista_vendas):
    """Devolve um dicionário com a quantidade de compras e o total gasto pelo cliente."""
    compras = [v for v in lista_vendas if v["cliente"] == nome]
    total = sum(calcular_total(v["quantidade"], v["preco"]) for v in compras)
    return {"cliente": nome, "qtd_compras": len(compras), "total_gasto": total}

for nome in sorted(set(v["cliente"] for v in vendas)):
    resumo = resumo_cliente(nome, vendas)
    print(f"{resumo['cliente']}: {resumo['qtd_compras']} compras, total de {resumo['total_gasto']}")