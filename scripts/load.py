from pyspark.sql import SparkSession

def main():
    print("--- Starting PostgreSQL Load Task ---")

    spark = SparkSession.builder \
        .appName("LoadToPostgres") \
        .master("local[2]") \
        .config("spark.driver.memory", "2g") \
        .config("spark.jars.packages", "org.postgresql:postgresql:42.6.0") \
        .getOrCreate()
    
    spark.sparkContext.setLogLevel("WARN")

    DB_URL = "jdbc:postgresql://postgres:5432/airflow"
    DB_PROPERTIES = {
        "user": "airflow",
        "password": "airflow", 
        "driver": "org.postgresql.Driver"
    }

    # Map the Teammate's Folder Names -> Your PostgreSQL Table Names
    folder_table_mapping = {
        "daily": "daily_analytics",
        "geographic": "geo_analytics",
        "yearly": "yearly_analytics",
        "monthly": "monthly_analytics",
        "fire_type": "fire_type_analytics",
        "confidence": "confidence_analytics",
        "hourly": "hourly_analytics"
    }

    print("Loading Analytics Parquet files...")
    for folder_name, table_name in folder_table_mapping.items():
        print(f" -> Injecting {folder_name} into table {table_name}...")
        try:
            # Read the folder from HDFS
            df = spark.read.parquet(f"hdfs://namenode:9000/data/processed/analytics/{folder_name}")
            # Write to PostgreSQL
            df.write.jdbc(url=DB_URL, table=table_name, mode="overwrite", properties=DB_PROPERTIES)
        except Exception as e:
            print(f" [!] Skipping {folder_name} - Folder not found or error occurred.")

    # Load the ML Predictions CSV
    print("\nLoading ML Predictions CSV...")
    try:
        df_ml = spark.read.option("header", True).option("inferSchema", True).csv("hdfs://namenode:9000/data/processed/ml/predictions.csv")
        df_ml.write.jdbc(url=DB_URL, table="fire_predictions", mode="overwrite", properties=DB_PROPERTIES)
    except Exception as e:
        print(" [!] Skipping ML Predictions - File not found or error occurred.")

    print("\n[SUCCESS] All available data is now live in PostgreSQL!")
    spark.stop()

if __name__ == "__main__":
    main()