import base64
from datetime import datetime, timedelta

from airflow import DAG
from airflow.sdk import task
from airflow.providers.ssh.operators.ssh import SSHOperator
from airflow.providers.standard.operators.python import PythonOperator

with DAG(
    dag_id="dynamic_mapping2",
    schedule=None
) as dag:
    
    my_ssh = SSHOperator.partial(
        task_id="ssh_echo",
        cmd_timeout=None,
        
    ).expand(
        ssh_conn_id = [
            "server_102",
            "server_103"
        ],
        command= [
            "echo $HOSTNAME ",
            "ls -al"
        ]
    )
    
    @task
    def read(value):
        print(len(value))
        for v in value:
            print(base64.b64decode(v).decode("utf-8"))
        
    read(my_ssh.output)
    