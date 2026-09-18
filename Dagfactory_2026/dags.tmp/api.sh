# !/bin/bash

# JWT 토큰 발급
BASE_URL="http://localhost:8080"
USER_ID="airflow"
USER_PW="airflow"

TOKEN=$(curl -s -X POST "${BASE_URL}/auth/token" \
  -H "Content-Type: application/json" \
  -d "{\"username\": \"${USER_ID}\", \"password\": \"${USER_PW}\"}" | jq -r '.access_token')

# API 호출
DAGRUN_URL="${BASE_URL}/api/v2/dags/api_conf/dagRuns"
LOGICAL_DATE="$(date -u +"%Y-%m-%dT%H:%M:%SZ")"

curl -X POST "${DAGRUN_URL}" \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d "{\"logical_date\":\"${LOGICAL_DATE}\",
        \"conf\": {
            \"param\": \"['ls -al', 'pwd']\"
        }
  }"