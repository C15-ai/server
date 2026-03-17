class MyDBManager:
    def __init__(self, host='localhost', user='postgres', password='12', database='u13_db', port=5432):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.port = port

    def __enter__(self):
        pass