from pyspark.sql import SparkSession

# Create Spark session
spark = SparkSession.builder \
    .appName("PrintTestJob") \
    .getOrCreate()

print("✅ Spark session created successfully!")
print(f"Spark version: {spark.version}")

# Create a simple DataFrame just to test Spark execution
data = [("Alice", 30), ("Bob", 25), ("Charlie", 35)]
df = spark.createDataFrame(data, ["name", "age"])

print("✅ DataFrame created!")
df.show()

# Stop Spark session
spark.stop()
print("✅ Spark session stopped.")
