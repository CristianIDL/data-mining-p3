"""
Preparación común de Online Retail para Parte 9 (Reglas de Asociación).
Genera estadísticas de limpieza, top 20 productos más/menos comprados
y matriz binaria (presencia/ausencia) en CSV y ARFF lista para WEKA/RapidMiner/SAS.
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_CSV = BASE_DIR / "data" / "raw" / "online_retail.csv"
OUT_DIR = BASE_DIR / "data" / "processed"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    df = pd.read_csv(RAW_CSV, dtype={"InvoiceNo": str, "StockCode": str})
    total_raw = len(df)

    # 1-3. Identificar cancelaciones (C...), devoluciones (Quantity <= 0) e inválidas
    cancelled = df["InvoiceNo"].astype(str).str.startswith("C", na=False)
    returns = df["Quantity"] <= 0
    invalid_price = df["UnitPrice"] <= 0
    missing_desc = df["Description"].isna()

    df_clean = df[~cancelled & ~returns & ~invalid_price & ~missing_desc].copy()
    df_clean["Description"] = (
        df_clean["Description"]
        .astype(str)
        .str.strip()
        .str.replace("'", "", regex=False)
        .str.replace('"', "", regex=False)
        .str.replace(",", " ", regex=False)
    )

    # 4-5. Productos y transacciones únicas
    unique_products = df_clean["Description"].nunique()
    unique_invoices = df_clean["InvoiceNo"].nunique()

    # 8-9. Top 20 más y menos comprados
    prod_counts = df_clean.groupby("Description")["Quantity"].sum().sort_values(ascending=False)
    top20 = prod_counts.head(20)
    bottom20 = prod_counts.tail(20)

    # 10. Cantidad de productos por transacción
    items_per_tx = df_clean.groupby("InvoiceNo")["Description"].nunique()

    summary = (
        f"Registros originales: {total_raw}\n"
        f"Canceladas (InvoiceNo empieza con C): {int(cancelled.sum())}\n"
        f"Devoluciones (Quantity <= 0): {int(returns.sum())}\n"
        f"Precio inválido (UnitPrice <= 0): {int(invalid_price.sum())}\n"
        f"Registros válidos tras limpieza: {len(df_clean)}\n"
        f"Productos únicos: {unique_products}\n"
        f"Transacciones únicas: {unique_invoices}\n"
        f"Productos por transacción -> Media: {items_per_tx.mean():.2f}, Mediana: {items_per_tx.median():.2f}, Max: {items_per_tx.max()}\n"
    )
    (OUT_DIR / "online_retail_resumen.txt").write_text(summary, encoding="utf-8")
    top20.to_csv(OUT_DIR / "online_retail_top20.csv", header=["TotalQuantity"])
    bottom20.to_csv(OUT_DIR / "online_retail_bottom20.csv", header=["TotalQuantity"])

    # 7. Matriz presencia/ausencia con los 50 productos más frecuentes (para que Apriori/FP-Growth no congelen la GUI)
    top50_names = df_clean["Description"].value_counts().head(50).index
    df_top = df_clean[df_clean["Description"].isin(top50_names)]
    basket = (
        df_top.assign(val=1)
        .pivot_table(index="InvoiceNo", columns="Description", values="val", aggfunc="max", fill_value=0)
    )
    basket.to_csv(OUT_DIR / "online_retail_basket_top50.csv")

    # Exportar ARFF nominal {0,1} para WEKA Apriori/FPGrowth
    arff_path = OUT_DIR / "online_retail_basket_top50.arff"
    with open(arff_path, "w", encoding="utf-8") as f:
        f.write("@RELATION online_retail_top50\n\n")
        for col in basket.columns:
            safe = "".join(c if c.isalnum() else "_" for c in col)[:50]
            f.write(f"@ATTRIBUTE item_{safe} {{0,1}}\n")
        f.write("\n@DATA\n")
        for row in basket.itertuples(index=False, name=None):
            f.write(",".join(map(str, row)) + "\n")

    print(summary)
    print(f"Matriz basket_top50: {basket.shape[0]} transacciones x {basket.shape[1]} productos.")


if __name__ == "__main__":
    main()
