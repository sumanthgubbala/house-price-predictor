
import great_expectations as gx
import pandas as pd



def validate_raw_data(path: str) ->None:

  df = pd.read_csv(path)
  context = gx.get_context()


  #build a suite of expectations

  suite = context.add_expectation_suite("house_price_raw")


  validator = context.get_validator(
    batch_request=..., #points at df
    expectation_suite=suite
  )

  # --- Column existence ---

  for col in ["Id", "SalePrice", "GrLivArea", "OverallQual"]:
    validator.expect_column_to_exist(col)
  
  # --- No nulls on critical columns ---
  for col in ["Id", "SalePrice", "GrLivArea", "OverallQual", "YearBuilt"]:
    validator.expect_column_values_to_not_be_null(col)
  
  # --- Range checks ---

  validator.expect_column_values_to_be_between(
    "SalePrice", min_value=10_000, max_value=800_000
  )

  validator.expect_column_values_to_be_between(
        "OverallQual", min_value=1, max_value=10
    )
  
  validator.expect_column_values_to_be_between(
        "GrLivArea", min_value=100, max_value=10_000
    )
  
  validator.expect_column_values_to_be_between(
        "YearBuilt", min_value=1800, max_value=2025
    )
  
  # --- Categorical set checks ---

  validator.expect_column_values_to_be_in_set(
        "MSZoning", value_set={"RL", "RM", "C (all)", "FV", "RH"}
    )
  
  validator.expect_column_values_to_be_in_set(
        "ExterQual", value_set={"Ex", "Gd", "TA", "Fa", "Po"}
    )
  
  # --- Row count sanity ---

  validator.expect_table_row_count_to_be_between(
        min_value=1000, max_value=5000
    )
  
  results = validator.validate()

  if not results["success"]:
    failed = [r for r in results["results"] if not r["success"]]
    for f in failed:
      print(f"FAILED: {f['expectation_config']['expectation_type']} "
                  f"on column '{f['expectation_config']['kwargs'].get('column')}'")
    
    raise ValueError(f"{len(failed)} expectation(s) failed — pipeline stopped.")
  
  print(f"Validation passed: {len(results['results'])} checks ok")




  


  





  


  
