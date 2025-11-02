from pyspark.sql import SparkSession
from pyspark.sql.functions import col, upper, when, lit, current_timestamp

# 1️⃣ Initialize Spark session
spark = SparkSession.builder \
    .appName("TransformData") \
    .config("spark.jars.packages", "org.postgresql:postgresql:42.7.3") \
    .getOrCreate()

print("✅ Spark session started")

# 2️⃣ Read raw data from CSV
input_path = "/opt/spark/data/sample.csv"
df = spark.read.csv(input_path, header=True, inferSchema=True)
print("✅ CSV file loaded")
df.show()

# 3️⃣ Basic cleansing and transformations
df_clean = (
    df \
    .withColumn("created_at", current_timestamp())
)

print("✅ Data transformed")
df_clean.show()

# 4️⃣ Write to Postgres (via JDBC)
df_clean.write \
    .format("jdbc") \
    .option("url", "jdbc:postgresql://postgres:5432/dwh") \
    .option("dbtable", "customers") \
    .option("user", "admin") \
    .option("password", "admin") \
    .option("driver", "org.postgresql.Driver") \
    .mode("overwrite") \
    .save()

print("✅ Data written successfully to Postgres")

spark.stop()
print("✅ Spark session stopped")
