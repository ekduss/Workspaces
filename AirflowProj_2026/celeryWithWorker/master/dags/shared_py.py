from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.python import PythonOperator

with DAG(
    dag_id='shared_py',
    catchup = False
) as dag:

    t_start = BashOperator(
        task_id='t_start',
        bash_command="echo 'start'"
    )

    t_py = PythonOperator(
        task_id='t_py',
        python_callable=print,
        op_args=["hello", "world"],
    )
    
    t_list = BashOperator(
        task_id='t_list',
        bash_command="ls -al /opt"
    )
    
    # t_run1 = BashOperator(
    #     task_id='t_run1',
    #     bash_command="/home/ubuntu/anaconda3/bin/conda run -n tanz-download-sst python /opt/airflow/tanzania/test.py"
    # )
    
    t_end = BashOperator(
        task_id='t_end',
        bash_command="echo 'end'"
    )

    # t_start >> t_py >> t_list >> t_run1 >> t_end
    t_start >> t_py >> t_list >> t_end