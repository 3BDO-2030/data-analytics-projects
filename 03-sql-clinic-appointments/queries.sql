-- Q1. Appointments by status, with share
SELECT status, COUNT(*) AS n, ROUND(100.0*COUNT(*)/SUM(COUNT(*)) OVER (),1) AS pct FROM appointments GROUP BY status ORDER BY n DESC;
-- Q2. Revenue and completed visits by department
SELECT d.dept_name, COUNT(*) AS completed_visits, SUM(a.fee) AS revenue, ROUND(AVG(a.wait_minutes),1) AS avg_wait_min
FROM appointments a JOIN doctors dr ON dr.doctor_id=a.doctor_id JOIN departments d ON d.dept_id=dr.dept_id
WHERE a.status='Completed' GROUP BY d.dept_name ORDER BY revenue DESC;
-- Q3. No-show rate by department
SELECT d.dept_name, ROUND(100.0*SUM(a.status='No-show')/COUNT(*),1) AS no_show_pct
FROM appointments a JOIN doctors dr ON dr.doctor_id=a.doctor_id JOIN departments d ON d.dept_id=dr.dept_id GROUP BY d.dept_name ORDER BY no_show_pct DESC;
-- Q4. Monthly completed visits and running total (window function)
WITH m AS (SELECT substr(appt_date,1,7) AS month, COUNT(*) AS visits FROM appointments WHERE status='Completed' GROUP BY 1)
SELECT month, visits, SUM(visits) OVER (ORDER BY month) AS running_total FROM m;
-- Q5. Doctors ranked by average wait time within their department
SELECT d.dept_name, dr.doctor_name, ROUND(AVG(a.wait_minutes),1) AS avg_wait,
       RANK() OVER (PARTITION BY d.dept_name ORDER BY AVG(a.wait_minutes)) AS rank_in_dept
FROM appointments a JOIN doctors dr ON dr.doctor_id=a.doctor_id JOIN departments d ON d.dept_id=dr.dept_id
WHERE a.status='Completed' GROUP BY d.dept_name, dr.doctor_name ORDER BY d.dept_name, rank_in_dept;
-- Q6. Visits by age group and gender
SELECT p.age_group, p.gender, COUNT(*) AS visits FROM appointments a JOIN patients p ON p.patient_id=a.patient_id WHERE a.status='Completed' GROUP BY 1,2 ORDER BY 1,2;
-- Q7. Patients with 3+ no-shows (candidates for reminder calls)
SELECT patient_id, COUNT(*) AS no_shows FROM appointments WHERE status='No-show' GROUP BY patient_id HAVING COUNT(*)>=3 ORDER BY no_shows DESC LIMIT 10;
-- Q8. Busiest weekday
SELECT CASE strftime('%w',appt_date) WHEN '0' THEN 'Sun' WHEN '1' THEN 'Mon' WHEN '2' THEN 'Tue' WHEN '3' THEN 'Wed' WHEN '4' THEN 'Thu' WHEN '5' THEN 'Fri' ELSE 'Sat' END AS weekday, COUNT(*) AS appts
FROM appointments GROUP BY strftime('%w',appt_date) ORDER BY appts DESC;
-- Q9. Share of total revenue per department (CTE)
WITH r AS (SELECT d.dept_name, SUM(a.fee) AS rev FROM appointments a JOIN doctors dr ON dr.doctor_id=a.doctor_id JOIN departments d ON d.dept_id=dr.dept_id GROUP BY 1)
SELECT dept_name, rev, ROUND(100.0*rev/(SELECT SUM(rev) FROM r),1) AS share_pct FROM r ORDER BY rev DESC;
-- Q10. Month with the highest no-show rate
SELECT substr(appt_date,1,7) AS month, ROUND(100.0*SUM(status='No-show')/COUNT(*),1) AS no_show_pct FROM appointments GROUP BY 1 ORDER BY no_show_pct DESC LIMIT 3;
