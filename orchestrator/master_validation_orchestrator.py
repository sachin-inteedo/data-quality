from scripts.validate_spark_df import run_validation
from pyspark.sql import SparkSession

def orchestrate_validations(datasets):
    spark = SparkSession.builder.appName("MasterValidationOrchestrator").getOrCreate()
    for ds_name, path in datasets.items():
        print(f"Running validation for {ds_name}...")
        df = spark.read.option("header", "true").csv(path, inferSchema=True)
        run_validation(df)
    spark.stop()
