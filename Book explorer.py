import sqlite3
import pandas as pd

conn=sqlite3.connect(':memory:')

conn.execute("""CREATE TABLE Author(
Author_Id INT PRIMARY KEY,
Author_Name TEXT NOT NULL UNIQUE);""")

conn.execute("""CREATE TABLE Book(
Book_Id INT PRIMARY KEY,
Book_Title TEXT NOT NULL,
Author_Id INT);""")

conn.executemany("INSERT INTO Author VALUES(?,?)",[
    (1,"J.K Rowling"),(2,"Angie Sage"),(3,"Rick Riordan"),
    (4,"Brandon Mull"),(5,"Mark Walden"),(6,"Jeanne Duprau"),
])

conn.executemany("INSERT INTO Book VALUES(?,?,?)",[
    (1,"Harry Potter and the chamber of secrets",1),
    (2,"Harry Potter and the half-blood prince",1),
    (3,"Septimus Heap-Magyk",2),
    (4,"Septimus Heap-Flyte",2),
    (5,"Percy Jackson and the sea of monsters",3),
    (6,"Percy Jackon and the lightning thief",3),
    (7,"Five Kingdoms-Time Jumpers",4),
])
conn.commit()

authors=pd.read_sql("SELECT * FROM Author",conn)
books=pd.read_sql("SELECT * FROM Book",conn)
print("Author Table:\n")
print(authors,"\n")
print("Books Table:\n")
print(books,"\n")

inner=pd.read_sql("SELECT Author.Author_Name,Book.Book_title FROM Author INNER JOIN Book ON Author.Author_id=Book.Author_id",conn)
print(inner)

print("\n")
left=pd.read_sql("SELECT Author.Author_Name,Book.Book_title FROM Author LEFT JOIN Book ON Author.Author_id=Book.Author_id",conn)
print(left)

print("\n")
cross=pd.read_sql("SELECT Author.Author_Name,Book.Book_title FROM Author CROSS JOIN Book WHERE Author.Author_id<=2",conn)
print(cross)

print("\n")
union=pd.read_sql("SELECT Author_Name AS Name,'Author' as Type FROM Author UNION SELECT Book_title as Name,'Book' as Type FROM Book",conn)
print(union)
conn.close()