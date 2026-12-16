# Análise de Vendas em Python

Pipeline de análise de dados de vendas, do banco de dados aos insights.

## O que o projeto faz

1. Cria um banco SQLite com a tabela de vendas e insere os registros
2. Lê os dados com pandas, converte as datas e verifica valores nulos
3. Calcula faturamento, ticket médio e participação percentual por categoria, evolução mensal e ranking de produtos
4. Gera 4 gráficos: faturamento por categoria, evolução mensal, distribuição de valores (boxplot) e ranking de produtos
5. Resume os principais insights da análise

## Principais resultados

- Eletrônicos concentram 69,3% do faturamento (R$ 6.100,00), com o maior ticket médio: R$ 1.016,67
- Janeiro foi o mês de maior faturamento (R$ 1.850,00)
- Roupas e Livros somam apenas 30,7% da receita, indicando oportunidade de campanhas para equilibrar as categorias

## Tecnologias

Python · SQLite · pandas · Matplotlib · Seaborn

## Como executar

```bash
pip install pandas matplotlib seaborn
python analise_vendas.py
```
