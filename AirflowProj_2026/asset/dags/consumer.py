from airflow import DAG
from airflow.sdk import Asset

from airflow.providers.standard.operators.python import PythonOperator

example = Asset('foo')

def get_asset():
    print('갱신한 asset 참조해서 다음 task 진행')

with DAG(
    dag_id='2_consumer'
    , catchup = False
    , schedule = [example]
) as dag:

    task_consumer = PythonOperator(
        task_id='t_consumer',
        python_callable=get_asset,
    )

    task_consumer
