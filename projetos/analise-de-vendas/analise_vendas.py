"""
Análise de Vendas com Python

Pipeline de análise de dados de vendas: banco SQLite, tratamento e
agregações com pandas e visualizações com Matplotlib/Seaborn.
"""



import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


sns.set_theme(style="whitegrid")


# PASSO 1: BANCO DE DADOS
conexao = sqlite3.connect('dados_vendas.db')
cursor = conexao.cursor()


# drop para nao dar erro se rodar o script de novo
cursor.execute('DROP TABLE IF EXISTS vendas1')

cursor.execute('''
CREATE TABLE vendas1 (
       id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
       data_venda DATE,
       produto TEXT,
       categoria TEXT,
       valor_venda REAL
)
''')


cursor.execute('''
INSERT INTO vendas1 (data_venda, produto, categoria, valor_venda) VALUES
       ('2023-01-01', 'Produto A', 'Eletrônicos', 1500.00),
       ('2023-01-05', 'Produto B', 'Roupas', 350.00),
       ('2023-02-10', 'Produto C', 'Eletrônicos', 1200.00),
       ('2023-03-15', 'Produto D', 'Livros', 200.00),
       ('2023-03-20', 'Produto E', 'Eletrônicos', 800.00),
       ('2023-04-02', 'Produto F', 'Roupas', 400.00),
       ('2023-05-05', 'Produto G', 'Livros', 150.00),
       ('2023-06-10', 'Produto H', 'Eletrônicos', 1000.00),
       ('2023-07-20', 'Produto I', 'Roupas', 600.00),
       ('2023-08-25', 'Produto J', 'Eletrônicos', 700.00),
       ('2023-09-30', 'Produto K', 'Livros', 300.00),
       ('2023-10-05', 'Produto L', 'Roupas', 450.00),
       ('2023-11-15', 'Produto M', 'Eletrônicos', 900.00),
       ('2023-12-20', 'Produto N', 'Livros', 250.00);
''')
conexao.commit()
print("Passo 1: Banco de dados criado e dados inseridos.\n")


#PASSO 2: TRATAMENTO DOS DADOS
df_vendas = pd.read_sql_query('SELECT * FROM vendas1', conexao)


# convertendo a data de str pra datetime para ordenar certo
df_vendas['data_venda'] = pd.to_datetime(df_vendas['data_venda'])
df_vendas['mes'] = df_vendas['data_venda'].dt.month
df_vendas['mes_nome'] = df_vendas['data_venda'].dt.strftime('%b/%Y')


print("Primeiras linhas do DataFrame:")
print(df_vendas.head(), "\n")
print("Estrutura dos dados:")
print(df_vendas.info(), "\n")
print("Valores nulos por coluna:")

print(df_vendas.isnull().sum(), "\n")


# PASSO 3: ANALISES
faturamento_categoria = df_vendas.groupby('categoria')['valor_venda'].sum().sort_values(ascending=False)
ticket_medio_categoria = df_vendas.groupby('categoria')['valor_venda'].mean().round(2)


evolucao_mensal = df_vendas.sort_values('data_venda').groupby('mes_nome', sort=False)['valor_venda'].sum()
ranking_produtos = df_vendas.sort_values('valor_venda', ascending=False)[['produto', 'categoria', 'valor_venda']]
participacao_pct = (faturamento_categoria / faturamento_categoria.sum() * 100).round(1)


print("Faturamento total por categoria:")
print(faturamento_categoria, "\n")
print("Ticket médio por categoria:")
print(ticket_medio_categoria, "\n")
print("Participação no faturamento (%):")
print(participacao_pct, "\n")
print("Top 5 produtos mais caros vendidos:")
print(ranking_produtos.head(5), "\n")


# PASSO 4: PLOTANDO OS GRAFICOS
# Grafico 1: Barras do faturamento
plt.figure(figsize=(8, 5))
grafico1 = sns.barplot(x=faturamento_categoria.index, y=faturamento_categoria.values, hue=faturamento_categoria.index,
palette='viridis', legend=False)
for i, valor in enumerate(faturamento_categoria.values):
  grafico1.text(i, valor + 20, f'R$ {valor:,.0f}', ha='center', fontweight='bold')
plt.title('Faturamento total por categoria (2023)', fontsize=13, fontweight='bold')
plt.xlabel('Categoria')
plt.ylabel('Faturamento (R$)')
plt.tight_layout()
plt.savefig('grafico1_faturamento_categoria.png', dpi=150)
plt.close()


# Grafico 2: Linha da evolucao mensal
plt.figure(figsize=(9, 5))
plt.plot(evolucao_mensal.index, evolucao_mensal.values, marker='o', linewidth=2, color='#2E86AB')
plt.fill_between(range(len(evolucao_mensal)), evolucao_mensal.values, alpha=0.15, color='#2E86AB')
plt.title('Evolução do faturamento ao longo de 2023', fontsize=13, fontweight='bold')
plt.xlabel('Mês')
plt.ylabel('Faturamento (R$)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('grafico2_evolucao_mensal.png', dpi=150)
plt.close()

# Grafico 3: Boxplot de distribuicao das vendas
plt.figure(figsize=(8, 5))
sns.boxplot(data=df_vendas, x='categoria', y='valor_venda', hue='categoria', palette='pastel', legend=False)
sns.stripplot(data=df_vendas, x='categoria', y='valor_venda', color='black', size=6, alpha=0.6)
plt.title('Distribuição do valor das vendas por categoria', fontsize=13, fontweight='bold')
plt.xlabel('Categoria')
plt.ylabel('Valor da venda (R$)')
plt.tight_layout()
plt.savefig('grafico3_distribuicao_valores.png', dpi=150)
plt.close()


# Grafico 4: Barras horizontais dos produtos
plt.figure(figsize=(8, 6))
ranking_ordenado = ranking_produtos.sort_values('valor_venda')
cores = ranking_ordenado['categoria'].map({'Eletrônicos': '#4C72B0', 'Roupas': '#DD8452', 'Livros': '#55A868'})
plt.barh(ranking_ordenado['produto'], ranking_ordenado['valor_venda'], color=cores)
plt.title('Ranking de produtos por valor de venda', fontsize=13, fontweight='bold')
plt.xlabel('Valor da venda (R$)')
plt.ylabel('Produto')
plt.tight_layout()
plt.savefig('grafico4_ranking_produtos.png', dpi=150)
plt.close()


print("Gráficos salvos com sucesso.\n")


# PASSO 5: METRICAS PRA INSIGHTS
categoria_top = faturamento_categoria.idxmax()
mes_top = evolucao_mensal.idxmax()
produto_top = ranking_produtos.iloc[0]['produto']


print("Insights da análise finalizados.")
print(f"Líder: {categoria_top} (R$ {faturamento_categoria.max():,.2f} | {participacao_pct[categoria_top]}%)")
print(f"Mes Pico: {mes_top}")
print(f"Top Produto: {produto_top}")
print(f"Maior Ticket: {ticket_medio_categoria.idxmax()} (R$ {ticket_medio_categoria.max():.2f})")


