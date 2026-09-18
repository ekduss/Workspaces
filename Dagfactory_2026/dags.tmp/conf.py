import base64
from datetime import datetime, timedelta

from airflow import DAG
from airflow.sdk import task
from airflow.providers.ssh.operators.ssh import SSHOperator
from airflow.providers.standard.operators.python import PythonOperator

with DAG(
    dag_id="api_conf",
    schedule=None
) as dag:
    
    # [GET] http://localhost:8080/api/v2/dags/api_conf/dagRuns : 리스트 보여줌
    # [POST] http://localhost:8080/api/v2/dags/api_conf/dagRuns : 실행
    
    # @task
    # def task2(**context):
    #     # conf = context.get("dag_run").conf or {}
    #     # post_result = conf.get("param")
    #     # result = list(post_result)
    #     result = dag_run.conf['param']
    #     return result
    
    # my_param = task2()
    
    # task1 = SSHOperator(
    #     task_id="task1",
    #     ssh_conn_id="server_102",
    #     cmd_timeout=None,
    #     command="echo {{}}"
    # )
    
    # @task.bash
    # def task3():
    #     print(f"dy test, {my_param}")
    #     return f"echo {my_param}"
    
    # task3 = SSHOperator.partial(
    #     task_id="task3",
    #     ssh_conn_id="server_102",
    #     cmd_timeout=None
    # ).expand(
    #     command=my_param
    # )
    
    @task.bash
    def task3(**kwargs):
        
        ssh = SSHOperator(
            task_id="task3_ssh",
            ssh_conn_id="server_102",
            cmd_timeout=None,
            command="echo '{{ dag_run.conf[\'param\'] }}'"
        )
        
        
        return f"echo {ssh.output}"
    
        # print(kwargs['conf.param'])
        # print("dy test, {{ dag_run.conf['param'] }}")
        # print(dir(context))
        # print(context.keys)
        # return "echo '{{ dag_run.conf[\"param\"] }}'"
    
    task3()