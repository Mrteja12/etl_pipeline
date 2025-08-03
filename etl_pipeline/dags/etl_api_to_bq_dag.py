from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from datetime import datetime
from scripts.extract.fetch_api_data import fetch_api_data
from scripts.load.upload_to_gcs import upload_to_gcs
from scripts.load.load_to_bq import load_to_bigquery

def extract_task():
    return fetch_api_data()

def upload_task(**kwargs):
    file_path = kwargs['ti'].xcom_pull(task_ids='extract')
    return upload_to_gcs('GCS Utils/electric_vehicles.csv')

def load_task(**kwargs):
    gcs_uri = kwargs['ti'].xcom_pull(task_ids='upload')
    load_to_bigquery(gcs_uri)

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2024, 1, 1),
    'retries': 1
}

dag = DAG(
    'etl_api_to_bq',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False
)

extract = PythonOperator(
    task_id='extract',
    python_callable=extract_task,
    dag=dag
)

upload = PythonOperator(
    task_id='upload',
    python_callable=upload_task,
    provide_context=True,
    dag=dag
)

load = PythonOperator(
    task_id='load',
    python_callable=load_task,
    provide_context=True,
    dag=dag
)

extract >> upload >> load