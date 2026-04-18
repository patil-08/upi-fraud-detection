import findspark
findspark.init()

from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("FraudDetection") \
    .getOrCreate()

df = spark.read.csv("data/creditcard.csv", header=True, inferSchema=True)

df.show(5)
print("Columns:", df.columns)