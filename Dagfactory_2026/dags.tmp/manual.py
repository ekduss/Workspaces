from airflow import DAG
from airflow.sdk import task
from airflow.providers.ssh.operators.ssh import SSHOperator

with DAG(
    dag_id="manual",
    schedule=None
) as dag:
    
    @task
    def ssh_execute():
        print("ssh start")
        
        my_ssh = SSHOperator(
            task_id="my_ssh",
            ssh_conn_id="server_102",
            cmd_timeout=None,
            command="echo $HOSTNAME"
        )
        
        my_ssh.execute()
        
        print("ssh fin")
        
    ssh_execute()