from scripts.validate_spark_df import run_validation
from pyspark.sql import SparkSession

def test_basic_validation():
    spark = SparkSession.builder.appName("TestFramework").getOrCreate()
    data = [("CUST_1", 100.0), ("CUST_2", 200.0), ("CUST_3", None)]
    df = spark.createDataFrame(data, ["customer_id", "amount"])
    result = run_validation(df)
    assert "statistics" in result
    spark.stop()
