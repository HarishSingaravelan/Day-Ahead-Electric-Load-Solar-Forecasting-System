from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'data_science_team',
    'depends_on_past': False,
    'start_date': datetime(2026, 1, 1),
    'email_on_failure': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'day_ahead_forecast',
    default_args=default_args,
    description='Daily ETL and Model Inference for Grid Load',
    schedule_interval='@daily',
    catchup=False,
) as dag:

    ingest = BashOperator(
        task_id='ingest_data',
        bash_command='python /opt/airflow/src/data_ingestion.py'
    )

    preprocess = BashOperator(
        task_id='preprocess_features',
        bash_command='python /opt/airflow/src/preprocessing.py'
    )

    train = BashOperator(
        task_id='train_model',
        bash_command='python /opt/airflow/src/train.py'
    )

    predict = BashOperator(
        task_id='generate_forecast',
        bash_command='python /opt/airflow/src/predict.py'
    )

    # Define the execution pipeline
    ingest >> preprocess >> train >> predict    