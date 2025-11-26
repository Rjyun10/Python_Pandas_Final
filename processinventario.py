import pandas as pd

def ler_cvs():
    df = pd.read_csv("PYTH_07_01_Inventario.csv", sep=";")
    return df

def total(df):
    df['PurchasePriceTotal'] = df['PurchasePrice']*df['StockQuantity']
    df['SalePriceTotal'] = df ['SalePrice']*df['StockQuantity']
    return df

def ordem_afabed(df):
    df = ler_cvs()
    Ordem_forneced = df.sort_values(by='Supplier', ascending=True)
    return Ordem_forneced

def preco_abaixo_60(df):
    df = ler_cvs()
    df_filtrado = df[(df['StockQuantity']>60) & (df['ReorderQuantity']>60)]
    return df_filtrado

def exportar(df, nome_arquivo):
    df.to_csv(nome_arquivo+".csv", index=False)
    df.to_excel(nome_arquivo+".xlsx", index=False)

def exec_tudo(df, nome_arquivo):
    exportar(df, nome_arquivo)


if __name__ == "__main__":
    df = ler_cvs()
    total_geral = total(df)
    ordem_fornec = ordem_afabed(df)
    preco60 = preco_abaixo_60(df)
    exec_tudo(total_geral, "processinventario_final")
    exec_tudo(ordem_fornec, "processinventario_fornecedores")
    exec_tudo(preco60, "processinventario_preços")
