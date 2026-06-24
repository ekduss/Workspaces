from airflow import DAG
from airflow.sdk import task

from airflow.providers.ssh.hooks.ssh import SSHHook
from airflow.providers.ssh.operators.ssh import SSHOperator
from airflow.providers.standard.operators.python import PythonOperator
from airflow.providers.standard.operators.bash import BashOperator

from check_server import compare_server, run_command

with DAG(
    dag_id='test_compare',
    schedule=None,
    catchup=False,
) as dag:
    
    compare_resources = PythonOperator(
        task_id='t_compare',
        python_callable=compare_server,
        op_kwargs={
            "connection_ids" : ["server_109", "server_108", "server_102"]
        }
    )
    
    conn_best_server = PythonOperator(
        task_id='t_conn',
        python_callable=run_command,
        op_kwargs={
            "previous_task_id":"t_compare",
            "command": "ls -al"
        }
    )
    
    compare_resources >> conn_best_server
    
'''
def run_command(previous_task_id, command, **context):
    conn_id = context["ti"].xcom_pull(task_ids=previous_task_id)
    ssh_hook = SSHHook(ssh_conn_id=conn_id)
    
    with ssh_hook.get_conn() as ssh:
        stdin, stdout, stderr = ssh.exec_command(command)
        print(stdout.read().decode())


def compare_server(connection_ids: list, **context):
    results = check_server(connection_ids)
    print_sorted(results)
    
    best = best_server(results)
    return best["server"]


def best_server(results):
    candidates = []
    
    for server, info in results.items():

        if "error" in info:
            continue

        cpu_ratio = (info["cpu"]["available_cores"] / info["cpu"]["total_cores"])
        mem_ratio = (info["memory"]["available_mb"] / info["memory"]["total_mb"])
        
        # CPU 70%, Memory 30%
        score = (
            cpu_ratio * 0.7
            + mem_ratio * 0.3
        )
        
        candidates.append(
            {
                "server": server,
                "score": round(score, 4),
                "cpu_ratio": round(cpu_ratio, 4),
                "mem_ratio": round(mem_ratio, 4),
            }
        )
        
    if not candidates:
        raise RuntimeError("사용 가능한 서버가 없습니다.")
    
    best = max(candidates, key=lambda x: x["score"])
    print(f"\nSelected Server = {best['server']}")
    return best


def print_sorted(results):
    # CPU 여유순 정렬
    sorted_by_cpu = sorted(
        results.items(),
        key=lambda x: x[1].get("cpu", {}).get("available_cores", 0),
        reverse=True,
    )
    
    # 메모리 여유순 정렬
    sorted_by_mem = sorted(
        results.items(),
        key=lambda x: x[1].get("memory", {}).get("available_mb", 0),
        reverse=True,
    )
    
    print("\n=== CPU Available Ranking ===")
    for server, info in sorted_by_cpu:
        if "cpu" in info:
            print(
                f"{server}: "
                f"{info['cpu']['available_cores']} cores available"
            )

    print("\n=== Memory Available Ranking ===")
    for server, info in sorted_by_mem:
        if "memory" in info:
            print(
                f"{server}: "
                f"{info['memory']['available_mb']} MB available"
            )


def check_server(connection_ids: list):
    results = {}
    
    for conn_id in connection_ids:
        ssh_hook = SSHHook(ssh_conn_id=conn_id)
        
        try:
            with ssh_hook.get_conn() as ssh_client:
                # CPU Core 수
                stdin, stdout, stderr = ssh_client.exec_command("nproc")
                total_cpu = int(stdout.read().decode().strip())
                
                # Load Average (1분)
                stdin, stdout, stderr = ssh_client.exec_command("cat /proc/loadavg")
                load_avg = float(stdout.read().decode().strip().split()[0])
                
                # 사용 가능한 CPU Core 추정
                available_cpu = max(round(total_cpu - load_avg, 2), 0)
                
                # Memory 정보(MB)
                mem_cmd = """
                awk '
                /MemTotal/ {total=$2}
                /MemAvailable/ {avail=$2}
                END {
                    printf "%d %d", total/1024, avail/1024
                }' /proc/meminfo
                """
                stdin, stdout, stderr = ssh_client.exec_command(mem_cmd)
                total_mem, available_mem = map(int, stdout.read().decode().strip().split())
                memory_usage_percent = round(((total_mem - available_mem) / total_mem) * 100, 2)
                
                # load_avg_1m : Load Average(부하 평균) 값 중 최근 1분 평균
                # CPU를 사용하려고 기다리는 프로세스가 얼마나 있는지
                results[conn_id] = {
                    "cpu": {
                        "total_cores": total_cpu,
                        "load_avg_1m": load_avg,
                        "available_cores": available_cpu,
                    },
                    "memory": {
                        "total_mb": total_mem,
                        "available_mb": available_mem,
                        "available_percent": round(
                            available_mem / total_mem * 100,
                            2
                        ),
                        "usage_percent": memory_usage_percent,
                    },
                }
                
        except Exception as e:
            results[conn_id] = {
                "error": str(e)
            }

    return results
'''