# 📊 Análise de Risco, Retorno e Dividendos – Ações da B3

Projeto de análise financeira desenvolvido como parte do meu portfólio acadêmico, com foco em **ações da B3**, utilizando **Python para extração e tratamento dos dados** e **Power BI para análise e visualização**.

O projeto avalia ativos e setores sob múltiplas dimensões de risco e retorno, aplicando métricas utilizadas em análises reais de mercado financeiro.

---

## 🎯 Objetivo do Projeto

Responder à pergunta central:

> **O retorno das ações analisadas compensa o risco assumido?**

Para isso, a análise considera não apenas a rentabilidade, mas também:
- Volatilidade
- Drawdown
- Retorno ajustado ao risco
- Estabilidade e qualidade dos dividendos

---

## 🧩 Estrutura do Projeto

```text
📁 data_extraction
 └── extract_b3_data.py   # Script em Python para extração dos dados via yfinance

📁 data
 ├── precos.csv           # Preços ajustados mensais
 ├── dividendos.csv       # Dividendos históricos
 └── empresas.csv         # Informações das empresas e setores

📁 dashboard
 └── analise_acoes_b3.pbix

README.md
🐍 Extração de Dados (Python)
Os dados foram extraídos utilizando a biblioteca yfinance, organizados por setor da economia.

O script em Python realiza:

Download de preços mensais ajustados (considerando splits e dividendos)

Extração de dividendos históricos

Organização e padronização dos dados em arquivos CSV

Preparação dos dados para consumo direto no Power BI

Principais bibliotecas utilizadas:

pandas

yfinance

datetime

📈 Métricas Utilizadas na Análise
Rentabilidade acumulada

Retorno mensal

Volatilidade anualizada

Drawdown médio e histórico

Sharpe Ratio

Dividend Yield médio

Volatilidade do Dividend Yield

Dividend Quality Score (métrica composta para avaliar consistência dos dividendos)

📊 Estrutura do Dashboard (Power BI)
1️⃣ Risco x Retorno
Evolução histórica da rentabilidade por setor

Análise da eficiência risco-retorno entre setores e ativos

2️⃣ Drawdown
Avaliação da profundidade das perdas ao longo do tempo

Comparação do comportamento dos setores em períodos de crise

3️⃣ Dividend Quality
Relação entre dividend yield médio e volatilidade dos dividendos

Identificação de ativos com dividendos mais estáveis

4️⃣ Vale o Risco?
Comparação entre retorno, volatilidade e Sharpe Ratio

Avaliação final do retorno ajustado ao risco assumido

🔍 Principais Insights
Setores diferentes podem apresentar retornos semelhantes com níveis de risco muito distintos.

Rentabilidade elevada não garante eficiência quando o risco é considerado.

Drawdown revela riscos que não aparecem ao analisar apenas o retorno acumulado.

Dividend yield alto nem sempre significa dividendos estáveis.

O Sharpe Ratio é essencial para avaliar se o retorno compensa o risco.

🛠️ Tecnologias Utilizadas
Python

Power BI

DAX

Pandas

yfinance

Excel (apoio)

🤖 Uso de Inteligência Artificial no Projeto
Durante o desenvolvimento deste projeto, utilizei ferramentas de Inteligência Artificial como apoio ao aprendizado e à produtividade, principalmente para:

Correção e refinamento de scripts em Python

Sugestões de melhorias de lógica e organização de código

Ideias de visualizações e métricas para análise financeira

Apoio na escrita de comentários e documentação do código

Todas as decisões analíticas, definição das métricas, estrutura do dashboard e interpretação dos resultados foram realizadas por mim, utilizando a IA apenas como ferramenta de suporte, de forma semelhante ao uso de documentação técnica e fóruns de programação.
