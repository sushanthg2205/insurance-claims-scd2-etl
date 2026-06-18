claims_df = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load(
        "/Volumes/insurance_dw/claims360/raw_files/claims.csv"
    )

claims_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable(
        "insurance_dw.claims360.fact_claims"
    )

display(
    spark.table(
        "insurance_dw.claims360.fact_claims"
    )
)