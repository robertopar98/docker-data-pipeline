from pyspark.sql import SparkSession

# 1️⃣ Create Spark session (no packages here — driver already added via Dockerfile)
spark = SparkSession.builder \
    .appName("TestPostgresConnection") \
    .getOrCreate()

print("✅ Spark session started")

# 2️⃣ JDBC connection properties
url = "jdbc:postgresql://postgres:5432/dwh"
properties = {
    "user": "admin",
    "password": "admin",
    "driver": "org.postgresql.Driver"
}

# 3️⃣ Try reading a small query
try:
    df = spark.read.jdbc(url=url, table="customers", properties=properties)
    print("✅ Connection successful! Data from Postgres:")
    df.show()
except Exception as e:
    print("❌ Connection failed:")
    print(e)

spark.stop()
