import pandas as pd
import yfinance as yf
from datetime import datetime

# Dicionário com os setores que quero analisar
setores_analise = {
    "Bancos": ["ITUB4.SA", "BBDC4.SA", "BBAS3.SA", "SANB4.SA", "BPAC3.SA"],
    "Energia": ["ENGI4.SA", "EGIE3.SA", "CPFE3.SA", "CMIG4.SA", "TAEE4.SA"],
    "Seguradoras": ["BBSE3.SA", "PSSA3.SA", "CXSE3.SA"],
    "Commodities": ["VALE3.SA", "SUZB3.SA", "SLCE3.SA", "GGBR4.SA", "USIM5.SA", "PETR4.SA", "KLBN4.SA"],
    "Varejo": ["MGLU3.SA", "LREN3.SA", "VIVA3.SA", "ASAI3.SA", "AMER3.SA"],
    "Saneamento": ["SBSP3.SA", "SAPR4.SA", "CSMG3.SA"]
}

# Periodo (desde 2018 até agora)
inicio = "2018-01-01"
fim = datetime.today().strftime('%Y-%m-%d')  # pega a data atual

# Listas onde vou guardar os dados
info_empresas = []
lista_precos = []
lista_dividendos = []

print("Começando a extração...")

# Loop 
for setor_nome, tickers_setor in setores_analise.items():
    
    for codigo in tickers_setor:
        print(f"Analisando {codigo}...")
        
        try:
            # Salvo informações básicas
            info_empresas.append({
                "Ticker": codigo,
                "Empresa": codigo.replace(".SA", ""),  # tiro o .SA pra ficar mais limpo
                "Setor": setor_nome
            })
            
            # ----- PEGANDO OS PREÇOS -----
            # Baixo os dados mensais 
            dados_acao = yf.download(codigo, 
                                     start=inicio, 
                                     end=fim, 
                                     interval="1mo", 
                                     auto_adjust=True,  # já ajusta split/dividendo
                                     progress=False)
            
            # pula se n tiver dados
            if dados_acao.empty:
                print(f"  -> Atenção: {codigo} sem dados")
                continue

           
            if isinstance(dados_acao.columns, pd.MultiIndex):
                dados_acao.columns = dados_acao.columns.get_level_values(0)

            
            dados_acao = dados_acao.reset_index()
            
            # Pego só as colunas que preciso
            df_preco = dados_acao[['Date', 'Close']].copy()
            df_preco.columns = ['Data', 'Preco_Ajustado']  # renomeio
            df_preco['Ticker'] = codigo  # adiciono a coluna do ticker
            lista_precos.append(df_preco)
            
            # ----- DIVIDENDOS -----
            acao_obj = yf.Ticker(codigo)
            dividendos = acao_obj.dividends
            
            # Filtro a partir da data inicial
            if len(dividendos) > 0:
                dividendos = dividendos.loc[dividendos.index >= pd.to_datetime(inicio).tz_localize(dividendos.index.tz)]
            
            # Segue se tiver dividendo
            if not dividendos.empty:
                df_div = dividendos.reset_index()
                df_div.columns = ['Data', 'Dividendos']
                df_div['Ticker'] = codigo
                # Tiro o fuso horário pra não dar problema depois
                df_div['Data'] = df_div['Data'].dt.tz_localize(None)
                lista_dividendos.append(df_div)
            else:
                # Se não tem dividendo ele só regista
                pass

        except Exception as erro:
            print(f"  -> Deu erro no {codigo}: {erro}")
            continue

print("Juntando tudo...")

# ----- DADOS DE PREÇO -----
if len(lista_precos) > 0:
    precos_completo = pd.concat(lista_precos, ignore_index=True)
    # Formato a data pra ficar mais limpa
    precos_completo['Data'] = pd.to_datetime(precos_completo['Data']).dt.date
    # Salvo em CSV com ; e vírgula decimal 
    precos_completo.to_csv("precos.csv", index=False, sep=';', decimal=',')
    print("  -> Arquivo 'precos.csv' salvo!")
else:
    print("  -> Cuidado: nenhum preço extraído")

# -----DIVIDENDOS -----
if len(lista_dividendos) > 0:
    dividendos_completo = pd.concat(lista_dividendos, ignore_index=True)
    dividendos_completo['Data'] = pd.to_datetime(dividendos_completo['Data']).dt.date
    dividendos_completo.to_csv("dividendos.csv", index=False, sep=';', decimal=',')
    print("  -> Arquivo 'dividendos.csv' salvo!")
else:
    print("  -> Aviso: nenhum dividendo encontrado (às vezes a API não retorna)")

# ----- INFO EMPRESAS -----
df_empresas = pd.DataFrame(info_empresas)
df_empresas.to_csv("empresas.csv", index=False, sep=';', decimal=',')
print("  -> Arquivo 'empresas.csv' salvo!")

print("\nPronto! Dados extraídos com sucesso.")
print("Agora é só analisar :)")