from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("Streaming")
    .getOrCreate()
)

schema = """
transaction_id STRING,
customer_id INT,
product_id INT,
region_id INT,
quantity INT,
amount DOUBLE,
ts STRING,
year INT,
month INT
"""

stream_df = (
    spark.readStream
    .schema(schema)
    .json("./data_local/json")
)

regions = spark.read.parquet(
    "./data_local/parquet/regions.parquet"
)

result = (
    stream_df
    .join(regions, "region_id")
    .groupBy("region_name")
    .count()
)

query = (
    result.writeStream
    .outputMode("complete")
    .format("console")
    .start()
)

query.awaitTermination()