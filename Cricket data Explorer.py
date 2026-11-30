import sqlite3
import pandas as pd

conn=sqlite3.connect('cricket.db')
cursor=conn.cursor()

cursor.executescript("""
DROP TABLE IF EXISTS Team;
DROP TABLE IF EXISTS Match;
DROP TABLE IF EXISTS Player_Match;

CREATE TABLE Team(
Team_Id INT PRIMARY KEY,
Team_Name TEXT);

CREATE TABLE Player_Match(
Match_Id INT,
Player_Id INT);

CREATE TABLE Match(
Match_Id INT PRIMARY KEY,
Season_Id INT,
Match_Winner INT,
Win_Margin INT);

INSERT INTO Team(Team_Id,Team_Name)VALUES
(1,"CSK"),(2,"DC"),(3,"LSG"),
(4,"GT"),(5,"MI"),(6,"RR"),(7,"RCB"),(8,"KKR");

INSERT INTO Match(Match_Id,Season_Id,Match_Winner,Win_Margin)VALUES
(1,7,5,35),(2,7,5,22),(3,8,5,45),(4,8,5,8),
(5,8,1,67),(6,8,6,19),(7,9,5,33),(8,9,1,28),
(9,9,5,12),(10,9,6,55),(11,9,3,38),(12,9,7,4);

INSERT INTO Player_Match(Match_Id,Player_Id)VALUES
(1,101),(1,102),(2,103),(3,101),(4,104),(5,102);
""")
conn.commit()
print("Database Ready!!")

tables=pd.read_sql("""SELECT * FROM sqlite_master WHERE type='Table';"""
                   ,conn)
print(tables)

matches=pd.read_sql("""SELECT * FROM Match;""",conn)
print(matches,"\n Rows and Columns:",matches.shape)

teams=pd.read_sql("""SELECT * FROM Team""",conn)
print(teams)

team_names=pd.read_sql("""SELECT Team_Id,Team_Name FROM Team;""",conn)
print(team_names)

player_matches=pd.read_sql("""SELECT Match_Id,Player_Id FROM Player_Match""",conn)
print(player_matches)

rr_wins=pd.read_sql("""SELECT * FROM Match WHERE Match_Winner==7;""",conn)
print(rr_wins)

mi_recent=pd.read_sql("""SELECT * FROM Match WHERE Match_Winner==5 AND Season_Id IN (8,9);""",conn)
print(mi_recent)

_R_teams=pd.read_sql("""SELECT * FROM Team WHERE Team_Name LIKE '%R';""",conn)
print(_R_teams)

R__teams=pd.read_sql("""SELECT * FROM Team WHERE Team_Name LIKE 'R%';""",conn)
print(R__teams)

win_margins=pd.read_sql("""SELECT MIN(Win_Margin),MAX(Win_Margin) FROM Match;""",conn)
print(win_margins)

seasons=pd.read_sql("""SELECT MIN(Season_Id),MAX(Season_Id) FROM Match;""",conn)
print(seasons)

conn.close()