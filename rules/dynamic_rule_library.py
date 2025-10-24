import os, json
import great_expectations as ge
from pyspark.sql.types import *

def load_suite_json(path):
    with open(path, "r") as f:
        return json.load(f)

def apply_dynamic_rules(ge_df, df, registry):
    """
    Dynamically detect Spark column data types and apply corresponding
    Great Expectations suite expectations.
    """
    for field in df.schema.fields:
        col = field.name
        dtype = field.dataType
        suite_file = None

        if isinstance(dtype, (IntegerType, LongType, FloatType, DoubleType, DecimalType)):
            suite_file = registry.get("numeric")
        elif isinstance(dtype, StringType):
            suite_file = registry.get("string")
        elif isinstance(dtype, BooleanType):
            suite_file = registry.get("boolean")
        elif isinstance(dtype, (DateType, TimestampType)):
            suite_file = registry.get("date")
        elif isinstance(dtype, ArrayType):
            suite_file = registry.get("array")
        elif isinstance(dtype, MapType):
            suite_file = registry.get("map")
        elif isinstance(dtype, StructType):
            suite_file = registry.get("struct")
        elif isinstance(dtype, BinaryType):
            suite_file = registry.get("binary")

        if suite_file and os.path.exists(suite_file):
            suite = load_suite_json(suite_file)
            for exp in suite["expectations"]:
                exp_type = exp["expectation_type"]
                kwargs = exp.get("kwargs", {})
                if hasattr(ge_df, exp_type):
                    getattr(ge_df, exp_type)(column=col, **kwargs)

    return ge_df
