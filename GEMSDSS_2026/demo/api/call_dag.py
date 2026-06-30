import json, requests
from datetime import datetime, timezone

# 토큰 발급
token_resp = requests.post(
    "http://10.121.101.103:8080/auth/token",
    json={
        "username": "airflow",
        "password": "airflow"
    }
)

access_token = token_resp.json()["access_token"]

# DAG 실행
resp = requests.post(
    "http://10.121.101.103:8080/api/v2/dags/run/dagRuns",
    headers={
        "Authorization": f"Bearer {access_token}"
    },json={
        "dag_run_id": f"manual__{datetime.now(timezone.utc).timestamp()}",
        "logical_date": datetime.now(timezone.utc).isoformat(),
        "conf": {
            "message": "hello airflow",
            "ssh_param": "ssh_operator_param_test!!"
        }
    }
)

data = json.loads(resp.text)
print(data)