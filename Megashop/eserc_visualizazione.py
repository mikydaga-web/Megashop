from pyspark.sql import SparkSession
from pyspark.sql.functions import sum
import matplotlib.pyplot as plt

spark = (
    SparkSession.builder
    .appName("Report")
    .getOrCreate()
)

df = spark.read.parquet(
    "./data_local/processed_sales"
)

fatturato = (
    df.groupBy("category")
    .agg(sum("amount").alias("fatturato"))
)

pdf = fatturato.toPandas()

plt.figure(figsize=(10, 6))

plt.bar(
    pdf["category"],
    pdf["fatturato"]
)

plt.title("Fatturato per Categoria")
plt.xlabel("Categoria")
plt.ylabel("Fatturato")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("fatturato_per_categoria.png")

plt.show()

print("Grafico salvato.")