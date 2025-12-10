from db import get_connection

def add_book(title, author, isbn):
    mydb = get_connection()
    mycursor = mydb.cursor()
    sql = "INSERT INTO books (title, author, ISBN) VALUES (%s, %s, %s)"
    values = (title, author, isbn)
    mycursor.execute(sql, values)
    mydb.commit()
    print("Book added successfully!")
    mycursor.close()
    mydb.close()

def search_books(search_title):
    mydb = get_connection()
    mycursor = mydb.cursor()
    sql = "SELECT * FROM books WHERE title LIKE %s"
    value = ("%" + search_title + "%",)
    mycursor.execute(sql, value)
    results = mycursor.fetchall()
    if results:
        for row in results:
            print(f"ID: {row[0]}, Title: {row[1]}, Author: {row[2]}, ISBN: {row[3]}")
    else:
        print("No books found.")
    mycursor.close()
    mydb.close()

def list_books():
    mydb = get_connection()
    mycursor = mydb.cursor()
    sql = "SELECT * FROM books"
    mycursor.execute(sql)
    results = mycursor.fetchall()
    if results:
        for row in results:
            print(f"ID: {row[0]}, Title: {row[1]}, Author: {row[2]}, ISBN: {row[3]}")
    else:
        print("No books in the library yet.")
    mycursor.close()
    mydb.close()

def delete_book(book_id):
    mydb = get_connection()
    mycursor = mydb.cursor()
    sql = "DELETE FROM books WHERE id = %s"
    value = (book_id,)
    mycursor.execute(sql, value)
    mydb.commit()
    print("Book deleted successfully!")
    mycursor.close()
    mydb.close()