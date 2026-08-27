from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("TestSpark").master("local[*]").getOrCreate()

data = [("Ali", 25), ("Sara", 30), ("Omar", 35)]
df = spark.createDataFrame(data, ["Name", "Age"])

df.show()

spark.stop()