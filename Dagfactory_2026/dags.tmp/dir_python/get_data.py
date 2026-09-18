import psycopg2 # conda install psycopg2-binary

def get_param():
    DB_HOST = "10.121.101.103"
    DB_NAME = "ekdus_db"
    DB_USER = "ekdus"
    DB_PASS = "asdf"
    DB_PORT = 5432
    
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            port=DB_PORT
        )
        
        query = "SELECT * FROM JOB WHERE id=1;"
        cur = conn.cursor()
        cur.execute(query)
        result = cur.fetchone()
        
        print(f"QUERY: {query}")
        print(f"RESULT: {result}")
        cur.close()
        
        return result[1]
        
    except (Exception, psycopg2.Error) as error:
        print(f"PostgreSQL 연결 또는 쿼리 실행 중 오류 발생: {error}")
    finally:
        conn.close()
        
    
if __name__ == '__main__':
    get_param()