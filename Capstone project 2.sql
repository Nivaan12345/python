CREATE TABLE IF NOT EXISTS Company(
Employee_id INT PRIMARY KEY,
Name TEXT,
Wage_hrs INT);

INSERT INTO Company(Employee_id,Name,Wage_hrs)VALUES
(5001,"Arnam Mehta",75),
(5002,"Alex Pot",69),
(5005,"Pgoor hafkr",90),
(5006,"Alor hdfgh",65);

SELECT * FROM Company WHERE Name LIKE "A%";
SELECT * FROM Company WHERE Name LIKE "%or%";
SELECT * FROM Company WHERE Wage_hrs>=73 OR Employee_id==5006;