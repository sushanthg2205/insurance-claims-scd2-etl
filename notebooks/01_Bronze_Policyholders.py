from pyspark.sql.functions import current_timestamp

# Read source file
policyholders_df = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load("/Volumes/insurance_dw/claims360/raw_files/policyholders.csv")

# Add ingestion timestamp
bronze_df = policyholders_df.withColumn(
    "ingestion_time",
    current_timestamp()
)

# Write Bronze table
bronze_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable(
        "insurance_dw.claims360.bronze_policyholders"
    )

display(bronze_df)