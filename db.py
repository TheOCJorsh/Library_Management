import mysql.connector

def get_connection():
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",            # replace with your username
        password="nam1234",  # replace with your password
        database="library_db"
    )
    return mydb