# =============================================
# Python, Aula 2: condicionais (if) e repetições (for)
# =============================================
# if / elif / else = o "SE" do Python (igual ao CASE WHEN do SQL)
#   - testa de cima para baixo e para no primeiro verdadeiro
#   - a INDENTAÇÃO (4 espaços) define o que está "dentro" do if ou do for
#   - toda linha de if, elif, else e for termina com dois-pontos (:)
# Comparações: ==  (igual)   !=  (diferente)   >  <  >=  <=
#   Atenção: = guarda um valor numa variável; == compara dois valores
# Lógica: and (as duas condições), or (pelo menos uma), not (inverte)
# for = repete um bloco para cada item de uma lista
# Acumulador: variável que começa em 0 e vai somando dentro do for (como o SUM do SQL)


# Exemplo 1: if / elif / else
total = 1200
if total >= 3000:
    print("Venda Alta")
elif total >= 300:
    print("Venda Média")
else:
    print("Venda Baixa")


# Exemplo 2: and / or
cidade = "Salvador"
idade = 25
if idade >= 18 and (cidade == "Salvador" or cidade == "Feira"):
    print("Cliente passa no filtro")   # lembra do exercício 11 de lógica?


# Exemplo 3: for (repetir para cada item)
produtos = ["Notebook", "Mouse", "Teclado"]
for produto in produtos:
    print(f"Produto: {produto}")


# Exemplo 4: range (sequência de números)
# range(1, 6) gera 1, 2, 3, 4, 5 (o último número NÃO entra)
for numero in range(1, 6):
    print(numero)


# =============================================
# Exercícios
# =============================================

vendas = [3500, 240, 300, 1200, 400, 3500]
quantidades = [1, 3, 2, 1, 5, 1]


# Exercício 1: classifique cada venda como Alta (3000 ou mais), Média (300 ou mais) ou Baixa
# Equivale ao CASE WHEN da aula 9 de SQL
for venda in vendas:
    if venda >= 3000:
        faixa = "Alta"
    elif venda >= 300:
        faixa = "Média"
    else:
        faixa = "Baixa"
    print(f"Venda de {venda}: {faixa}")


# Exercício 2: conte quantas vendas são Atacado (quantidade 3 ou mais) e quantas são Varejo
# Resultado: 2 de atacado e 4 de varejo
atacado = 0
varejo = 0
for quantidade in quantidades:
    if quantidade >= 3:
        atacado += 1     # += 1 é o mesmo que atacado = atacado + 1
    else:
        varejo += 1
print(f"Atacado: {atacado} | Varejo: {varejo}")


# Exercício 3: some só as vendas acima de 1000 e conte quantas são
# Equivale a SUM e COUNT com WHERE venda > 1000. Resultado: 3 vendas, total 8200
total_acima = 0
qtd_acima = 0
for venda in vendas:
    if venda > 1000:
        total_acima += venda
        qtd_acima += 1
print(f"Vendas acima de 1000: {qtd_acima}, somando {total_acima}")


# Exercício 4: encontre a maior venda SEM usar max()
# Mesmo método do exercício 14 de lógica: guarda o primeiro e compara com cada um
maior = vendas[0]
for venda in vendas:
    if venda > maior:
        maior = venda
print(f"Maior venda (sem max): {maior}")


# Exercício 5 (desafio): FizzBuzz de 1 a 15 (exercício 13 de lógica!)
# % é o resto da divisão: n % 3 == 0 significa "n é múltiplo de 3"
# Lição: testar o "múltiplo dos dois" PRIMEIRO, senão ele nunca é alcançado
for n in range(1, 16):
    if n % 3 == 0 and n % 5 == 0:
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)