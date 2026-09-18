from airflow import DAG
from airflow.sdk import task
from airflow.providers.ssh.operators.ssh import SSHOperator
from airflow.providers.standard.operators.python import PythonOperator

from dir_python.get_data import get_param

with DAG(
    dag_id = "aaia_param",
    schedule = None,
    catchup = False,
) as dag:
    
    run_get_data = PythonOperator(
        task_id='run_get_data',
        python_callable=get_param
    )
    
    @task(task_id='print_data')
    def print_data(**kwargs):
        value = kwargs['ti'].xcom_pull(task_ids='run_get_data')
        return value
    
    cmd_param = print_data()
    cmd_conda = '/home/ubuntu/anaconda3/bin/conda run -n '
    cmd_home = '/home/ubuntu/tanzania/test'
    
    run_py = SSHOperator(
        task_id = 'run_py',
        ssh_conn_id = 'server_102',
        command = f'{cmd_conda} test python {cmd_home}/db_result.py {cmd_param} '
    )
    
    run_shell = SSHOperator(
        task_id = 'run_shell',
        ssh_conn_id = 'server_102',
        command = f'bash /home/ubuntu/dayeon/myshell.sh '
    )
    
    run_get_data >> cmd_param >> run_py >> run_shell