import mysql.connector


class Db:
    def __init__(self):
        self.cnx = mysql.connector.connect(
            host='localhost',
            user='pk42',
            password='1234',
            database='demo_pk42'
        )
        self.cur = self.cnx.cursor()
