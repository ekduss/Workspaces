from airflow import DAG
from airflow.sdk import Asset
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.ssh.operators.ssh import SSHOperator

oda_chl_end = Asset('oda_chl_end')

with DAG(
    dag_id = "oda_email",
    schedule = [oda_chl_end],
    catchup = False
) as dag:
    
    cmd_conda = '/home/ubuntu/anaconda3/bin/conda run -n '
    cmd_home = '/home/ubuntu/dayeon/tanzania_test'
    cmd_env = f'{cmd_home}/.env'
    
    run_email = SSHOperator(
        task_id = 'run_email',
        ssh_conn_id = 'server_102',
        command = f'{cmd_conda} tanz-minio python {cmd_home}/send_email.py {cmd_env} '
    )
    
    run_email