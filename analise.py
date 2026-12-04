'''
pip install pandas matplotlib seaborn
'''
from pathlib import Path
import pandas as pd 

pasta = Path(__file__).parent

for arquivo in ["query_01.csv", "query_02.csv"]:
    if not (pasta / arquivo).exists():
        raise FileNotFoundError(f"Salve {arquivo} na pasta {pasta}")

# =====================================================================
# EXERCÍCIO 1 — Carregar e conhecer a base de vendas
# Pergunta: o que tem neste arquivo?
# =====================================================================

# a) Leitura (exemplo resolvido). O Oracle exporta os nomes das colunas em
#    MAIÚSCULAS; a segunda linha passa tudo para minúsculas.

vendas = pd.read_csv(pasta / "query_01.csv")
vendas.columns = vendas.columns.str.lower()
print(vendas.columns.tolist())

# b) Mostre o formato, as 5 primeiras linhas e os tipos das colunas.
#    Dica: .shape, .head() e .info()
print(vendas.head())
print(vendas.shape)
vendas.info()

# c) A coluna data_pedido veio como texto (object). Converta para data.
#    Dica: pd.to_datetime(...)
vendas["data_pedido"] = pd.to_datetime(vendas["data_pedido"])

# d) Quantos pedidos, lojas e produtos diferentes existem?
#    Dica: .nunique() nas colunas order_id, loja e produto
print("Pedidos:", vendas["order_id"].nunique())                 
print("Lojas:", vendas["loja"].nunique())                       
print("Produtos:", vendas["produto"].nunique())                 

# =====================================================================
# EXERCÍCIO 2 — Qualidade dos dados
# Pergunta: posso confiar neste arquivo para calcular médias e totais?
# =====================================================================

# a) Conte os nulos de cada coluna e as linhas duplicadas.
#    Confira: 0 nulos e 0 duplicadas.
print("Linhas duplicadas:", vendas.duplicated().sum())
print("Total de nulos:", vendas.isnull().sum())

# b) O WHERE da Query 1 funcionou? Conte os valores da coluna status.
#    Confira: só COMPLETE, 3806.
print(vendas["status"].value_counts()) 

# c) Qual a data do primeiro e do último pedido? Dica: .min() e .max()
print("Primeiro pedido:", vendas["data_pedido"].min().date())
print("Último pedido:  ", vendas["data_pedido"].max().date())

# =====================================================================
# EXERCÍCIO 3 — Estatística descritiva do valor do item
# =====================================================================

valor = vendas["valor_item"]

# a) Média, mediana, mínimo, máximo e desvio padrão
print(f"Média: {valor.mean():,.2f}") 
print(f"Mediana: {valor.median():,.2f}") 
print(f"Mínimo: {valor.min():,.2f}")
print(f"Máximo: {valor.max():,.2f}")
print(f"Desvio padrão: {valor.std():,.2f}")

# b) Média x mediana, Quantidade por item
print(f"Assimetria (skew): {valor.skew():.2f}")
print(vendas["quantidade"].value_counts().sort_index())

# c) Rode describe() nas colunas preco_unitario, quantidade e valor_item.
print(vendas[["preco_unitario", "quantidade", "valor_item"]].describe())

# d) Qual o faturamento total (soma de valor_item)?
print(f"Faturamento total: {valor.sum():,.2f}")