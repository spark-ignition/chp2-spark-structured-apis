# Example 2.1: DataFrame Basics

from pyspark.sql import SparkSession
from pyspark.sql import DataFrame

# create a new SparkSession (or use the existing one if it exists)
spark = SparkSession.builder.appName("pets-example").getOrCreate()

pets_df: DataFrame = spark.createDataFrame([
    ("Fluffy", "dog", 10),
    ("Claws", "cat", 2),
    ("Buffy", "horse", 25),
], ["name", "kind", "age"])

# print the schema of the DataFrame
pets_df.printSchema()

# print the data in the DataFrame
pets_df.show()
