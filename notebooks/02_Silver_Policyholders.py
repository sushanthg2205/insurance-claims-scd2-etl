from pyspark.sql.functions import *

# Read Bronze
bronze_df = spark.table(
    "insurance_dw.claims360.bronze_policyholders"
)

# Clean and standardize
silver_df = bronze_df.select(
    col("policyholder_id"),
    upper(trim(col("name"))).alias("name"),
    upper(trim(col("city"))).alias("city"),
    col("phone"),
    upper(trim(col("marital_status"))).alias("marital_status"),
    lower(trim(col("email"))).alias("email")
)

# Remove duplicates
silver_df = silver_df.dropDuplicates(
    ["policyholder_id"]
)

# Valid records
valid_df = silver_df.filter(
    col("email").contains("@")
)

# Error records
error_df = silver_df.filter(
    ~col("email").contains("@")
)

# Save error records
error_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable(
        "insurance_dw.claims360.error_policyholders"
    )

# Save Silver
valid_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable(
        "insurance_dw.claims360.silver_policyholders"
    )

display(valid_df)