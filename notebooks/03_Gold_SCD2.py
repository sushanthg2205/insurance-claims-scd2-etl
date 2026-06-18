from pyspark.sql.functions import *
from delta.tables import DeltaTable

silver_df = spark.table(
    "insurance_dw.claims360.silver_policyholders"
)

# Initial load structure
gold_df = silver_df \
    .withColumn("phone", col("phone").cast("string")) \
    .withColumn("start_date", current_timestamp()) \
    .withColumn("end_date", lit(None).cast("timestamp")) \
    .withColumn("is_current", lit("Y")) \
    .withColumn("version", lit(1))

# Create table if first run
gold_df.write.format("delta") \
    .mode("append") \
    .saveAsTable(
        "insurance_dw.claims360.dim_policyholders"
    )

display(
    spark.table(
        "insurance_dw.claims360.dim_policyholders"
    )
)