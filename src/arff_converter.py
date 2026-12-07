'''
arff_converter.py: conversor para solucionar problemas de online_retail.csv
'''

import pandas as pd

path = 'data/raw/online_retail.csv'

# 1. Cargar el CSV original
df = pd.read_csv(path, encoding='ISO-8859-1')

# 2. Limpiar comillas simples y dobles en la descripción
df['Description'] = (
    df['Description']
    .fillna('?')
    .astype(str)
    .str.replace('"', '', regex=False)
    .str.replace("'", '', regex=False)
    .str.strip()
)

# 3. Reemplazar nulos en CustomerID por '?' y asegurar formato texto/nominal donde corresponde
df['CustomerID'] = df['CustomerID'].fillna('?').astype(str).str.replace('.0', '', regex=False)
df['InvoiceNo'] = df['InvoiceNo'].astype(str)
df['StockCode'] = df['StockCode'].astype(str)
df['Country'] = df['Country'].astype(str)

# 4. Escribir cabecera y datos en formato ARFF nativo de Weka
with open('online_retail.arff', 'w', encoding='utf-8') as f:
    f.write('@RELATION online_retail\n\n')
    f.write('@ATTRIBUTE InvoiceNo STRING\n')
    f.write('@ATTRIBUTE StockCode STRING\n')
    f.write('@ATTRIBUTE Description STRING\n')
    f.write('@ATTRIBUTE Quantity NUMERIC\n')
    f.write('@ATTRIBUTE InvoiceDate DATE "yyyy-MM-dd HH:mm:ss"\n')
    f.write('@ATTRIBUTE UnitPrice NUMERIC\n')
    f.write('@ATTRIBUTE CustomerID STRING\n')
    f.write('@ATTRIBUTE Country STRING\n\n')
    f.write('@DATA\n')
    
    for row in df.itertuples(index=False):
        # Encerrar los campos STRING y DATE entre comillas simples de forma segura
        desc = row.Description if row.Description == '?' else f"'{row.Description}'"
        cust = row.CustomerID if row.CustomerID == '?' else f"'{row.CustomerID}'"
        f.write(f"'{row.InvoiceNo}','{row.StockCode}',{desc},{row.Quantity},'{row.InvoiceDate}',{row.UnitPrice},{cust},'{row.Country}'\n")

print("Archivo online_retail.arff generado con éxito.")