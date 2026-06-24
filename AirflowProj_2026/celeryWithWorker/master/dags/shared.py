from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.ssh.operators.ssh import SSHOperator

with DAG(
    dag_id='shared_ssh',
    catchup = False
) as dag:

    t_start = BashOperator(
        task_id='t_bash',
        bash_command="echo 'start'"
    )

    t_ssh = SSHOperator(
        task_id='t_ssh',
        ssh_conn_id='conn_server_1',
        command='ls -al',
        do_xcom_push=False
    )

    t_end = BashOperator(
        task_id='t_bash',
        bash_command="echo 'end'"
    )

    t_start >> t_ssh >> t_end