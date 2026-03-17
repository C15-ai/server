import psycopg2


class MyDBManager:
    def __init__(self, host='localhost', user='postgres', password='12', database='u13_db', port=5432):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.port = port

    def __enter__(self):
        pass


conn = psycopg2.connect(
    host='localhost',
    user='postgres',
    password='12',
    database='u13_db',
    port=5432
)
conn.autocommit = True
curr = conn.cursor()
curr.execute(
    """
    """
)
# conn.commit()
conn.close()
