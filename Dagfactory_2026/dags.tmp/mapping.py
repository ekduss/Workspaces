from datetime import datetime, timedelta

from airflow import DAG
from airflow.sdk import task
from airflow.providers.ssh.operators.ssh import SSHOperator
from airflow.providers.standard.operators.python import PythonOperator

with DAG(
    dag_id="dynamic_mapping",
    start_date=datetime(2026,9,15),
    schedule=None
) as dag:
    
    # @task
    # def calculate_day(n=30):
    #     today = datetime.now()
    #     start_date = today - timedelta(days=n)
    #     print(f"{start_date.strftime("%Y-%m-%d")} ~ {today.strftime("%Y-%m-%d")}")
    
    # calculate_day.expand(n=[30, 40, 50])
    
    
    @task
    def calculate_day2(n, target):
        target_date = datetime.strptime(target, "%Y-%m-%d")
        start_date = target_date - timedelta(days=n)
        print(f"{start_date.strftime("%Y-%m-%d")} ~ {target_date.strftime("%Y-%m-%d")}")
    
    calculate_day2.partial(target="2000-09-15").expand(n=[30, 40, 50])
    
    
    '''
    # expand 테스트
    
    @task
    def get_data(x: int):
        return x+1

    @task
    def get_summarize(values: list):
        total = sum(values)
        print(f"total: {total}")

    values = get_data.expand(x=[1,2,3])
    get_summarize(values)
    '''
    
    '''
    # partial
    @task
    def get_multiply(x:int, y:int):
        return x*y

    @task
    def print_data(values):
        print(list(values))
        
    
    values = get_multiply.partial(y=10).expand(x=[1,2,3])
    print_data(values)
    '''
    
    # def get_data():
    #     my_list = [
    #         {'id':1, 'name':'kim', 'class':3},
    #         {'id':2, 'name':'Lee', 'class':5},
    #         {'id':3, 'name':'Choi', 'class':7},
    #     ]
    #     return my_list
    
    # def add_teacher(**student):
    #     if student.get('class') == 3:
    #         student.update({'teacher': 'Gang'})
    #     elif student.get('class') == 5:
    #         student.update({'teacher': 'Lim'})
    #     else:
    #         student.update({'teacher': 'Go'})
            
    #     print(student)
        

    
    # # t_add_teacher = PythonOperator.partial(
    # #     task_id='t_add_teacher',
    # #     python_callable=add_teacher
    # # ).expand(op_kwargs=t_get_data.output)
    
    # t_add_teacher2 = SSHOperator.partial(
    #     task_id='t_add_teacher2',
    #     ssh_conn_id='server_102',
    #     cmd_timeout=None
    # ).expand(
    #     command = t_get_data.output
    # )
    
    # def get_command():
    #     cmd_list = []
        
    #     for i in range(0,2):
    #         cmd = f"/home/ubuntu/anaconda3/bin/python /home/ubuntu/dayeon/dynamnic/call_param.py test-{i} "
    #         cmd_list.append(cmd)
            
    #     return cmd_list
    
    # t_get_data = PythonOperator(
    #     task_id='t_get_data',
    #     python_callable=get_command
    # )
    
    # t_ssh = SSHOperator.partial(
    #     task_id="t_ssh",
    #     ssh_conn_id="server_102",
    #     cmd_timeout=None
    # ).expand(
    #     command = t_get_data.output
    # )
