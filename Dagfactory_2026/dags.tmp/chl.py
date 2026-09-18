from airflow import DAG
from airflow.sdk import Asset
from airflow.providers.ssh.operators.ssh import SSHOperator

oda_chl_end = Asset('oda_chl_end')

with DAG(
    dag_id = "oda_chl",
    schedule = None,
    catchup = False,
) as dag:
    
    cmd_conda = '/home/ubuntu/anaconda3/bin/conda run -n '
    cmd_home = '/home/ubuntu/dayeon/tanzania_test'
    cmd_env = f'{cmd_home}/.env'
    
    run_setting = SSHOperator(
        task_id = 'run_initialize',
        ssh_conn_id = 'server_102',
        command = f'{cmd_conda} test python {cmd_home}/setting.py '
    )
    
    run_download = SSHOperator(
        task_id = 'run_download',
        ssh_conn_id = 'server_102',
        command = f'{cmd_conda} tanz-download python {cmd_home}/chl/01_download/Chl_download_tanzania.py {cmd_env} ',
        cmd_timeout = None
    )
    
    run_main = SSHOperator(
        task_id = 'run_main',
        ssh_conn_id = 'server_102',
        command = f'{cmd_conda} tanz-chl python {cmd_home}/chl/02_final/UST21_merged_Chl_main.py {cmd_env} ',
        cmd_timeout = None
    )

    run_image = SSHOperator(
        task_id = 'run_image',
        ssh_conn_id = 'server_102',
        command = f'{cmd_conda} tanz-chl-img python {cmd_home}/chl/02_final/Make_output.py {cmd_env} ',
        cmd_timeout = None
    )

    run_saved = SSHOperator(
        task_id = 'run_saved',
        ssh_conn_id = 'server_102',
        command = f'{cmd_conda} tanz-minio python {cmd_home}/chl/03_minio/save_minio.py {cmd_env} ',
        cmd_timeout = None,
        outlets = [oda_chl_end]
    )
    
    run_setting >> run_download >> run_main >> run_image >> run_saved