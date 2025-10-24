from rules.dynamic_rule_library import apply_dynamic_rules
import great_expectations as ge
import yaml, json, os
from datetime import datetime

def run_validation(df, registry_path="config/suite_registry.yml", result_dir="results/json"):
    with open(registry_path, "r") as f:
        registry = yaml.safe_load(f)
    ge_df = ge.dataset.SparkDFDataset(df)
    ge_df = apply_dynamic_rules(ge_df, df, registry)
    result = ge_df.validate()
    result_json = result.to_json_dict()

    os.makedirs(result_dir, exist_ok=True)
    path = os.path.join(result_dir, f"validation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
    with open(path, "w") as f:
        json.dump(result_json, f, indent=2)
    return result_json
