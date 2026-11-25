CREATE TABLE IF NOT EXISTS Community_activity(
Person_id INT PRIMARY KEY,
Act_Name TEXT,
Type TEXT,
Day TEXT,
Participants INT,
Duration_mins INT);

INSERT INTO Community_activity(Person_id,Act_name,Type,Day,Participants,Duration_mins)VALUES
(1,"Yoga Class","Wellness","Monday",18,60),
(2,"Art Workshop","Creative","Tuesday",12,90),
(3,"Chess Club","Games","Wednesday",16,75),
(4,"Dance Practice","Wellness","Thursday",20,60),
(5,"Coding Club","Learning","Friday",14,90),
(6,"Book Circle","Learning","Saturday",10,60),
(7,"Painting Club","Creative","Sunday",15,75),
(8,"Football Practice","Sports","Sunday",22,90),
(9,"Meditation Hour","Wellness","Sunday",13,45);

SELECT * FROM Community_activity
SELECT Act_Name,Type,Participants FROM Community_activity ORDER BY Participants ASC;
SELECT Act_Name,Type,Participants FROM Community_activity ORDER BY Participants DESC;
SELECT Act_Name,Type,Participants FROM Community_activity ORDER BY Type ASC,Participants ASC;
SELECT Act_Name,Type,Participants FROM Community_activity ORDER BY Participants DESC LIMIT 3;
SELECT Act_Name,Type,Participants,Duration_mins FROM Community_activity ORDER BY Duration_mins ASC LIMIT 5;
SELECT Type,COUNT(*) AS "No. of Activities" FROM Community_activity GROUP BY Type;
SELECT Type,COUNT(*) AS "No. of Activities",SUM(Participants) AS "Total Participants",AVG(Duration_mins) AS "Average time taken" FROM Community_activity GROUP BY Type;
SELECT Type,COUNT(*) AS "No. of Activities" FROM Community_activity GROUP BY Type HAVING COUNT(*)>=2;
SELECT Type,COUNT(*) AS "No. of Activities",SUM(Participants) AS "Total Participants",AVG(Duration_mins) AS "Average time taken" FROM Community_activity GROUP BY Type HAVING AVG(Participants)>=15;