import pymysql


class Database:

    @staticmethod
    def connect():

        return pymysql.connect(

            host="localhost",

            user="root",

            password="root",

            database="automation"
        )

    @staticmethod
    def execute(query):

        conn = Database.connect()

        cur = conn.cursor()

        cur.execute(query)

        rows = cur.fetchall()

        conn.close()

        return rows