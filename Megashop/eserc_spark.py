from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("MegaShop_ETL")
    .getOrCreate()
)

transactions = spark.read.parquet(
    "./data_local/parquet/transactions_batch_*.parquet"
)

products = spark.read.parquet(
    "./data_local/parquet/products.parquet"
)

regions = spark.read.parquet(
    "./data_local/parquet/regions.parquet"
)

df_final = (
    transactions
    .join(products, "product_id", "left")
    .join(regions, "region_id", "left")
    .select(
        "transaction_id",
        "region_name",
        "category",
        "amount",
        "year"
    )
)

df_final.show(10)

(
    df_final.write
    .mode("overwrite")
    .partitionBy("year")
    .parquet("./data_local/processed_sales")
)

print("ETL completata.")