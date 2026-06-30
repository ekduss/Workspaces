### docker compose 배포

<br>

```bash
docker compose build
docker compose up airflow-init
docker compose up -d
http://localhost:8080
```

<br>

### dags 생성 했는데, Web UI에서 확인하지 못 할 때

<br>

```bash
docker exec -it [container_name] bash
airflow dags list
>> No data

airflow dags reserialize
>> data
```

<br>

### ssh conn id 설정
```text
ssh_conn_id: server_102
host: 10.121.101.102
username: ubuntu
password: ust8898865
```

<br>

### Permission denied
```text
dags 또는 logs 디렉토리 권한 문제일 수 있으므로, 소유자를 root에서 [user]로 변경
혹은, 삭제 후 재생성
```