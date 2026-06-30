import ast, base64, json, pendulum
from datetime import datetime, timedelta

from airflow import DAG
from airflow.sdk import task, Variable, TaskGroup
from airflow.providers.ssh.operators.ssh import SSHOperator
from airflow.providers.http.operators.http import HttpOperator

from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.python import PythonOperator

import os, sys
path_current = os.path.dirname(__file__)
sys.path.insert(0, path_current)
from py.example1 import inner_python_funcion_1, inner_python_funcion_2

with DAG(
    dag_id='run',
    start_date = datetime(2026, 5, 29, tzinfo=pendulum.timezone('Asia/Seoul')),
    schedule = None,
    catchup=False
) as dag:
    
    test_bash = BashOperator(
        task_id='t_bash',
        bash_command="echo 'BashOperator test1, api msg={{ dag_run.conf['message'] }}'"
    )
    
    test_bash2 = BashOperator(
        task_id='t_bash_value',
        bash_command=f"echo 'test - {path_current}'"
    )
    
    test_py = PythonOperator(
        task_id='t_python',
        python_callable=inner_python_funcion_1
    )
    
    test_py_param = PythonOperator(
        task_id='t_python_param',
        python_callable=inner_python_funcion_2,
        op_kwargs={'p1':'foooooo'}
    )
    
    test_ssh = SSHOperator(
        task_id='t_ssh',
        ssh_conn_id='tanzania-dev',
        command='ls -al && /home/ubuntu/anaconda3/bin/python --version '
    )
    
    test_ssh_runPy = SSHOperator(
        task_id='t_ssh_runPy',
        ssh_conn_id='tanzania-dev',
        command='/home/ubuntu/anaconda3/bin/python  /home/ubuntu/example2.py ' # ssh_server/example2.py
    )
    
    test_ssh_runPy2 = SSHOperator(
        task_id='t_ssh_runPy2',
        ssh_conn_id='tanzania-dev',
        command="/home/ubuntu/anaconda3/bin/python  /home/ubuntu/example2.py {{ dag_run.conf['ssh_param'] }}" # ssh_server/example2.py
    )
    
    test_bash >> test_bash2 >> test_py >> test_py_param >> test_ssh >> test_ssh_runPy >> test_ssh_runPy2