import sqlite3
import pandas as pd

conn=sqlite3.connect('Cities.db')
conn.execute("DROP TABLE IF EXISTS City;")

conn.execute("""CREATE TABLE City(
City_Id INT PRIMARY KEY,
City_Name TEXT NOT NULL UNIQUE,
Country TEXT NOT NULL,
Population INT,
Is_Capital TEXT DEFAULT 'No');""")
conn.commit()
print("Table printed successfully!")

conn.execute("""INSERT INTO City(City_Id,City_Name,Country,Population,Is_Capital)VALUES
(1,"Tokyo","Japan",13960000,"Yes"),
(2,"Nairobi","Kenya",4397000,"Yes"),
(3,"Mumbai","India",20667656,"No"),
(4,"Sao Paulo","Brazil",12325232,"No"),
(5,"London","United Kingdom",9541000,"Yes");""")
conn.execute("INSERT INTO City(City_Id,City_Name,Country)VALUES(6,'Sydney','Australia');")
conn.commit()
print("Rows printed successfully!")

Cities=pd.read_sql("SELECT * FROM City",conn)
print(Cities)

try:
    conn.execute("INSERT INTO City VALUES(1,'Cairo','Egypt',21323000,'Yes');")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:",e)
    print("City_Id 1 already belongs to Tokyo - PRIMARY KEY must be unique.")

try:
    conn.execute("INSERT INTO City VALUES(7,'Berlin',NULL,3645000,'Yes');")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:",e)
    print("Country is NOT NULL - Every row must provide a country value.")

try:
    conn.execute("INSERT INTO City VALUES(8,'Tokyo','Japan',99999,'Yes');")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:",e)
    print("City_Name is UNIQUE - 'Tokyo' is already in the table.")

sydney=pd.read_sql("""SELECT City_Name,Country,Is_Capital FROM City WHERE City_Name=='Sydney';""",conn)
print(sydney)
print("Is_Capital was not given - DEFAULT 'No' was used automatically.")

all_cities=pd.read_sql("""SELECT City_Name,Country,Population FROM City;""",conn)
print(all_cities)

missing=pd.read_sql("""SELECT City_Name FROM City WHERE Population IS NULL;""",conn)
print("Cities with no population data:")
print(missing)

has_data=pd.read_sql("""SELECT City_Name,Population FROM City WHERE Population IS NOT NULL;""",conn)
print("Cities with Population data")
print(has_data)

conn.close()