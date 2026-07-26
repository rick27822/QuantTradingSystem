import sqlite3

class Database:
    def __init__(self,db_path):
        self.conn = sqlite3.connect(db_path)

    def create_table(self):

        sql='''
        CREATE TABLE IF NOT EXISTS market_data (
        timestamp TEXT,
        open REAL,
        high REAL,
        low REAL,
        close REAL,
        volume INTEGER
        )
        '''
        self.conn.execute(sql)
        self.conn.commit()

    def insert_data(self,data):
        sql = '''
        INSERT INTO market_data 
        VALUES (?,?,?,?,?,?)
        '''
        self.conn.execute(sql,
                          (data.timestamp, data.open, data.high, data.low, data.close, data.volume)
                          )
        self.conn.commit()

    def query_data(self):
        cursor = self.conn.execute("SELECT * FROM market_data")
        return cursor.fetchall()

    def close(self):
        self.conn.close()