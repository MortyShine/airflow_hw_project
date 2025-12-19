import datetime as dt
import os
import sys

from airflow.models import DAG
from airflow.operators.python import PythonOperator


path = '/opt/airflow'
os.environ['PROJECT_PATH'] = path
sys.path.insert(0, path)


from modules.pipeline import pipeline
from modules.predict import predict
# <YOUR_IMPORTS>

args = {
    'owner': 'airflow',
    'start_date': dt.datetime(2022, 6, 10),
    'retries': 1,
    'retry_delay': dt.timedelta(minutes=1),
    'depends_on_past': False,
}

with DAG(
        dag_id='car_price_prediction',
        schedule="00 15 * * *",
        default_args=args,
) as dag:
    run_pipeline = PythonOperator(
        task_id='pipeline',
        python_callable=pipeline,
    )

    generate_predictions = PythonOperator(
        task_id='predict',
        python_callable=predict,
    )

    run_pipeline >> generate_predictions
    # <YOUR_CODE>

