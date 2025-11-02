import argparse
import yaml
import os, shutil, glob
from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *

def get_spark_type(type_str):
    mapping = {
        "string": StringType(),
        "integer": IntegerType(),
        "int": IntegerType(),
    }
    return mapping.get(type_str.lower(), StringType())


# Creating the Spark Session

spark = SparkSession.builder \
        .appName("BronzeIngestionEngine") \
        .getOrCreate()

# Opening YAML Source config

CONFIG_PATH = "/opt/spark/configs/ingestion_config.yaml"

with open(CONFIG_PATH, "r") as f:
    config  = yaml.safe_load(f)

# Selecting the sources

sources = config["sources"]

for src in sources:

    # Source Information 

    file_path       = src["file_path"]
    source_name     = src["name"]
    file_format     = src["file_format"]
    target_table    = src["target_table"]
    options         = src.get("read_options")
    schema          = src.get("schema")
    archive         = src.get("archive") 
    mode            = src.get("mode", "append")

    # Database Information 

    url     = os.getenv("DB_URL")
    props   = {
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "driver": "org.postgresql.Driver"
    }

    # Selecting the available files (if applicable) in the path 

    files = glob.glob(file_path)

    if not files:

        print(f"No files found for pattern: {file_path}")
    
    else: 
    
        print(f"Ingesting source: {source_name}...")

        files = glob.glob(file_path)
        print(files)
        
        # Reading the files 

        df = spark.read \
            .format(file_format) \
            .options(**options) 
        
        if schema:
            fields = [StructField(f["name"], get_spark_type(f["type"]), True) for f in schema]
            df = df \
                .schema(StructType(fields))

        df = df \
            .load(file_path)

        # Adding metadata columns

        df_bronze = df \
            .withColumn("_ingested_time", current_timestamp()) \
            .withColumn("_file_name", regexp_extract(input_file_name(), r"([^/]+$)", 1))

        df_bronze.show()


        # Writing into the Database

        df_bronze.write.jdbc(
            url=url,
            table=target_table,
            mode=mode,
            properties=props,
        )

        # Moving to Archive
        
        if archive:

            archive_dir = os.path.join(os.path.dirname(file_path), "archive")
            os.makedirs(archive_dir, exist_ok=True)

            for f in files:

                file_name = os.path.basename(f)
                dest = os.path.join(archive_dir, file_name)
                shutil.move(f, dest)
                print(f"Moved {file_name} to {archive_dir}")

# Stopping the SparkSession

spark.stop()