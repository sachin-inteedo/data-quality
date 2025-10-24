import os, sys, json, yaml
from datetime import datetime
from pyspark.sql import SparkSession
import great_expectations as ge
from rules.dynamic_rule_library import apply_dynamic_rules

def run_validation(df, registry_path="config/suite_registry.yml", result_dir="results/json"):
    """
    Generic Spark + GE Validation Runner
    """
    os.makedirs(result_dir, exist_ok=True)
    with open(registry_path, "r") as f:
        registry = yaml.safe_load(f)

    ge_df = ge.dataset.SparkDFDataset(df)
    ge_df = apply_dynamic_rules(ge_df, df, registry)
    result = ge_df.validate()
    result_json = result.to_json_dict()

    result_file = os.path.join(result_dir, f"validation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
    with open(result_file, "w") as f:
        json.dump(result_json, f, indent=2)

    print(f"✅ GE Validation Completed: {result_file}")
    print(result_json["statistics"])

    return result_json

if __name__ == "__main__":
    spark = SparkSession.builder.appName("GEFrameworkValidation").getOrCreate()
    if len(sys.argv) < 2:
        print("Usage: spark-submit run_validation.py <path_to_dataset>")
        sys.exit(1)
    df = spark.read.option("header", "true").csv(sys.argv[1], inferSchema=True)
    run_validation(df)
    spark.stop()
