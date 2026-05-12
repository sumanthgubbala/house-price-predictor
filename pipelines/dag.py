
from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from pipelines.validate import validate_raw_data
from pipelines.featurize import run_featurization
