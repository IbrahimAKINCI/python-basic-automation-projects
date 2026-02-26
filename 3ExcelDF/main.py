import pandas as pd

df = pd.read_excel("data.xlsx")

total_sales = df["Sales"].sum()
average_sales = df["Sales"].mean()

result_df = pd.DataFrame({
    "Metric": ["Total Sales", "Average Sales"],
    "Value": [total_sales, average_sales]
})

result_df.to_excel("result.xlsx", index=False)

print("Excel analizi tamamlandı.")
