from pyspark.sql.functions import *

df = spark.table(
    "insurance_dw.claims360.dim_policyholders"
)

# Null checks
null_df = df.filter(
    col("policyholder_id").isNull()
)

# Duplicate checks
duplicate_df = df.groupBy(
    "policyholder_id"
).count().filter(
    "count > 1"
)

# Record count
record_count = df.count()

print(f"Total Records: {record_count}")

display(duplicate_df)
display(null_df)