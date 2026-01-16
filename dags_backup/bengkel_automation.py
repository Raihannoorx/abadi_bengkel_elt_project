from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'Han Data Engineer',
    'retries': 0,
    'retry_delay': timedelta(minutes=1),
}

with DAG(
    dag_id='pipeline_bengkel_otomatis',
    default_args=default_args,
    description='Pipeline Latihan ELT',
    start_date=datetime(2023, 1, 1),
    schedule_interval='@daily',
    catchup=False,
) as dag:

    # Task 1: Jalankan Script Python (Extract & Load)
    # Perhatikan: Kita masuk ke folder project 'latihan_elt' dulu
    task_1 = BashOperator(
        task_id='1_sedot_data',
        bash_command='cd ~/projects/latihan_elt && source venv/bin/activate && python3 extract_load.py'
    )

    # Task 2: Jalankan dbt (Transform)
    task_2 = BashOperator(
        task_id='2_olah_data_dbt',
        bash_command='cd ~/projects/latihan_elt/abadi_dbt && dbt run'
    )

    # Task 3: Test Data
    task_3 = BashOperator(
        task_id='3_test_kualitas',
        bash_command='cd ~/projects/latihan_elt/abadi_dbt && dbt test'
    )

    task_1 >> task_2 >> task_3