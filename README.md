**Aluno:** Leonardo Prado **Turma:** Visualização de Dados e Business Intelligence T4

## Objetivo

Analisar as vendas e o estoque de uma loja de roupas com uma loja Online e 22 lojas físicas, para responder:

1. Quanto vale uma venda típica, e quais produtos e lojas mais faturam?
2. Como o estoque está distribuído pelas lojas e pelos continentes?
3. O estoque de cada loja combina com o quanto ela vende?

## Base de dados

| Tabela | O que guarda | Fato ou Dimensão? |
| -- | -- | -- |
| CO.CUSTOMERS | Informações cadastrais de clientes | DIMENSÃO |
| CO.INVENTORY | Estoque de cada produto em cada loja | FATO |
| CO.ORDERS | Pedidos: data, cliente, loja e status (COMPLETE, CANCELLED, REFUNDED) | FATO |
| CO.ORDER_ITEMS | Itens de cada pedido: produto, preço cobrado e quantidade | FATO |
| CO.PRODUCTS | Produtos e preço de tabela | DIMENSÃO |
| CO.SHIPMENTS | Lógistica | FATO |
| CO.STORES | Lojas: nome (cidade), endereço, latitude e longitude. A loja Online não tem endereço | DIMENSÃO |