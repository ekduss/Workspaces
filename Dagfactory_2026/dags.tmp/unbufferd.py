from airflow import DAG
from airflow.sdk import task
from airflow.providers.ssh.operators.ssh import SSHOperator
from airflow.providers.standard.operators.python import PythonOperator

from dir_python.get_data import get_param

with DAG(
    dag_id = "unbuffered",
    schedule = None,
    catchup = False,
) as dag:
    
    
    
    # run_basic = SSHOperator(
    #     task_id = 'run_basic',
    #     ssh_conn_id = 'server_102',
    #     command = f'{cmd_conda} test python {cmd_home}/test.py ',
    #     cmd_timeout = None
    # )
    
    # print("asdf", flush=True) < 옵션 추가 해야됨
    cmd_conda = '/home/ubuntu/anaconda3/bin/conda run --no-capture-output -n '
    cmd_home = '/home/ubuntu/dayeon/unbuffered'
    
    run_unbuffered = SSHOperator(
        task_id = 'run_unbuffered',
        ssh_conn_id = 'server_102',
        command = f'{cmd_conda} test python {cmd_home}/test.py ',
        cmd_timeout = None
    )
    
    run_random_error = SSHOperator(
        task_id = 'run_random_error',
        ssh_conn_id = 'server_102',
        command = f'{cmd_conda} test python {cmd_home}/error.py ',
        cmd_timeout = None
    )
    
    run_unbuffered >> run_random_error
    
    # run_basic >> run_unbuffered