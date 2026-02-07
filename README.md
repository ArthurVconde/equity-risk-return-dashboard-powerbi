📊 Análise de Risco, Retorno e Dividendos – Ações da B3

Análise de ações da B3 utilizando Python para extração de dados e Power BI para avaliação de risco, retorno, drawdown e qualidade dos dividendos.



🎯 Objetivo do Projeto

Responder à pergunta central:

O retorno das ações analisadas compensa o risco assumido?

A análise considera múltiplas dimensões de risco e retorno, indo além da rentabilidade simples.



🐍 Extração de Dados (Python)

Os dados foram extraídos utilizando a biblioteca yfinance, organizados por setor da economia.

O script em Python realiza:

Download de preços mensais ajustados (splits e dividendos)

Extração de dividendos históricos

Organização dos dados em arquivos CSV

Padronização para consumo no Power BI

----

Bibliotecas utilizadas:

pandas

yfinance

datetime
----

📈 Métricas Utilizadas na Análise

Rentabilidade acumulada

Retorno mensal

Volatilidade anualizada

Drawdown médio e histórico

Sharpe Ratio

Dividend Yield médio

Volatilidade do Dividend Yield

Dividend Quality Score (métrica composta)
----

📊 Estrutura do Dashboard (Power BI)

1️⃣ Risco x Retorno

Evolução histórica da rentabilidade por setor

Análise da eficiência risco-retorno

2️⃣ Drawdown

Avaliação da profundidade das perdas

Comparação entre setores em períodos de crise

3️⃣ Dividend Quality

Relação entre dividend yield médio e volatilidade dos dividendos

Identificação de dividendos consistentes vs instáveis

4️⃣ Vale o Risco?

Comparação entre retorno, volatilidade e Sharpe Ratio

Avaliação do retorno ajustado ao risco
----

🔍 Principais Insights

Setores diferentes podem apresentar retornos semelhantes com níveis de risco muito distintos

Rentabilidade elevada não garante eficiência quando o risco é considerado

Drawdown revela riscos que não aparecem ao analisar apenas o retorno acumulado

Dividend yield alto nem sempre significa dividendos estáveis

O Sharpe Ratio é essencial para avaliar se o retorno compensa o risco
----

🛠️ Tecnologias Utilizadas

Python

Power BI

DAX

Pandas

yfinance

Excel (apoio)
----

🤖 Uso de Inteligência Artificial no Projeto

Durante o desenvolvimento deste projeto, utilizei ferramentas de Inteligência Artificial como apoio ao aprendizado e à produtividade, principalmente para:

Correção e refinamento de scripts em Python

Sugestões de melhorias de lógica e organização de código

Ideias de visualizações e métricas para análise financeira

Apoio na escrita de comentários e documentação do código

Todas as decisões analíticas, definição das métricas, estrutura do dashboard e interpretação dos resultados foram realizadas por mim, utilizando a IA apenas como ferramenta de suporte, de forma semelhante ao uso de documentação técnica e fóruns de programação.
