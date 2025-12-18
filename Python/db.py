from mysql.connector import Error
import mysql.connector

def connection():
    try:
        conn = mysql.connector.connect(
            host = 'localhost',
            username = 'root',
            password = 'XXXXX', # Your DataBase PassWord 
            database = 'user_management'
        )
        return conn
    except Error as e:
        print(f'Database Connection Error : {e}')
        return None
