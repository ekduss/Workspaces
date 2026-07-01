from airflow import DAG
from airflow.sdk import Asset

from airflow.providers.standard.operators.python import PythonOperator

# Airflow가 데이터 간 관계를 명시적으로 인식할 수 있도록 하는 추상화 단위
example = Asset('foo')

def set_asset():
    print('여기서 asset을 직접적으로 업데이트 하면 됨.')

with DAG(
    dag_id='1_producer'
    , catchup = False
) as dag:

    task_producer = PythonOperator(
        task_id='t_producer',
        python_callable=set_asset,
        outlets=[example]
    )

    task_producer
