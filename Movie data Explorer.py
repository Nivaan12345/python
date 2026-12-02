import sqlite3
import pandas as pd

conn=sqlite3.connect('movies.db')
cursor=conn.cursor()

cursor.executescript("""
DROP TABLE IF EXISTS Movie;
DROP TABLE IF EXISTS Actor;
DROP TABLE IF EXISTS Movie_Actor;

CREATE TABLE Movie(
Movie_Id INT PRIMARY KEY,
Title TEXT,
Genre TEXT,
Year INT,
Rating REAL,
Duration INT);

CREATE TABLE Actor(
Actor_Id INT,
Actor_Name TEXT,
Birth_Year INT,
Country TEXT);

CREATE TABLE Movie_Actor(
Movie_Id INT,
Actor_Id INT);

INSERT INTO MOVIE(Movie_Id,Title,Genre,Year,Rating,Duration)VALUES
(1,"The Lion King","Animation",1994,8.5,88),
(2,"Toy Story","Animation",1995,8.3,81),
(3,"Frozen","Animation",2013,7.4,102),
(4,"Moana","Animation",2016,7.6,107),
(5,"Spider-Man","Action",2002,7.3,121),
(6,"Black Panther","Action",2012,8.0,134),
(7,"Avengers","Action",2012,8.0,143),
(8,"Matilda","Drama",1996,7.0,98),
(9,"Home Alone","Comedy",1990,7.7,103),
(10,"Elf","Animation",2003,6.9,97),
(11,"Coco","Animation",2017,8.4,105),
(12,"Interstellar","Drama",2014,8.6,169);

INSERT INTO Actor(Actor_Id,Actor_Name,Birth_Year,Country)VALUES
(1,'Tom Hanks',1956,'USA'),
(2,'Idris Elba',1972,'UK'),
(3,'Chadwick Boseman',1976,'USA'),
(4,'Scarlett Johansson',1984,'USA'),
(5,'Macaulay Culkin',1980,'USA'),
(6,'Will Smith',1968,'USA'),
(7,'Meryl Streep',1949,'USA'),
(8,'Lupita Nyongo',1983,'Kenya'),
(9,'Priyanka Chopra',1982,'India'),
(10,'Jackie Chan',1954,'China');

INSERT INTO Movie_Actor(Movie_Id,Actor_Id)VALUES
(1,2),(2,1),(5,1),(6,3),(6,8),(7,4),(8,7),(9,5),(11,2),(12,1);
""")
conn.commit()
print("Database Ready!!")

unique_genre=pd.read_sql("""SELECT DISTINCT(Genre) AS Unique_genres FROM Movie""",conn)
print(unique_genre)

countries=pd.read_sql("""SELECT DISTINCT(Country) AS Unique_countries FROM Actor""",conn)
print(countries)

rating=pd.read_sql("""SELECT Title,Rating,Duration FROM Movie ORDER BY Rating DESC""",conn)
print(rating)

Movie_Age=pd.read_sql("""SELECT Title,Rating,Year,Duration FROM Movie ORDER BY Year DESC""",conn)
print(Movie_Age)

Actor_Age=pd.read_sql("""SELECT Actor_Name,Birth_Year,Country FROM Actor ORDER BY Birth_Year ASC""",conn)
print(Actor_Age)

Action=pd.read_sql("""SELECT AVG(Rating) AS avg_rating,COUNT(Genre) AS Number_of_genres FROM Movie WHERE Genre='Action'""",conn)
print(Action)

Animation=pd.read_sql("""SELECT SUM(Duration),COUNT(Genre) FROM Movie WHERE Genre='Animation'""",conn)
print(Animation)

Avg_rating=pd.read_sql("""SELECT Title,Genre,AVG(Rating) AS Avg_rating FROM Movie""",conn)
print(Avg_rating)

Avg_duration=pd.read_sql("""SELECT Title,Year,AVG(Duration) as Avg_Duration FROM Movie WHERE Genre='Action'""",conn)
print(Avg_duration)

no_of_movies_by_genre=pd.read_sql("""SELECT AVG(Rating),COUNT(Title) FROM Movie GROUP BY Genre""",conn)
print(no_of_movies_by_genre)

conn.close()