# airflow-example

<br>

## LIST
[checkServerResource](#checkserverresource)<br>
[celeryWithWorker](#celeryWithWorker)<br>


<br>

## celeryWithWorker


<br>

## checkServerResource
Airflow에 등록된 SSH Connection 서버들의 현재 자원 상태를 확인하여, 가장 여유가 있는 서버를 자동으로 선택하고 작업을 수행하는 DAG

<br>

### 주요 기능
* Airflow SSH Connection을 이용한 서버 자원 조회
* CPU 부하(Load Average) 기반 사용 가능 CPU 계산
* 사용 가능한 메모리 조회
* 서버별 자원 상태 비교 및 순위 산정
* 가장 여유 있는 서버 자동 선택
* 선택된 서버에서 명령어 실행

<br>

### 동작 순서
1. 등록된 서버 목록 조회
2. 각 서버의 CPU 및 메모리 정보 수집
3. 서버별 자원 점수 계산
4. 가장 여유 있는 서버 선택
5. 선택된 서버에서 명령어 실행

<br>

### 자원 계산 방식

* CPU<br>
CPU 사용 가능량은 다음과 같이 계산합니다.<br>
사용 가능 CPU = 전체 CPU Core 수 - Load Average(1분)<br>

    ```
    <예시>
    전체 Core 수: 16
    Load Average: 4.5
    사용 가능 CPU ≈ 11.5 Core
    ```
<br>

* Memory<br>
메모리는 Linux의 MemAvailable 값을 사용합니다.<br>
    ```
    사용 가능 메모리 = MemAvailable
    ```
<br>

* 서버 점수 산정<br>
CPU와 메모리 사용 가능 비율을 계산한 후 가중치를 적용합니다.<br>

    * 점수 = (CPU 비율 × 0.7) + (메모리 비율 × 0.3)
    * CPU 비율 = 사용 가능 CPU / 전체 CPU
    * 메모리 비율 = 사용 가능 메모리 / 전체 메모리