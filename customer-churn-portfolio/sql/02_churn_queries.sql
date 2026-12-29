SELECT geography, isactivemember, COUNT(*) AS clients, SUM(exited) AS churned, ROUND(AVG(exited) * 100,2)
	AS churn_pct
FROM public.bank_churn
GROUP BY geography, isactivemember
ORDER BY churn_pct DESC;
SELECT
	CASE
		WHEN age < 30 THEN 'до 30'
		WHEN age BETWEEN 30 AND 44 THEN '30-44'
		WHEN age BETWEEN 45 AND 59 THEN '45-59'
		ELSE '60+'
	END AS age_group, COUNT(*) AS clients, SUM(exited) AS churned, ROUND(AVG(exited) * 100,2)
	AS churn_pct
FROM public.bank_churn
GROUP BY 1
ORDER BY churn_pct DESC;


SELECT isactivemember, COUNT(*) AS clients, SUM(exited) AS churned, ROUND(AVG(exited) *100, 2)
AS churn_pct
FROM public.bank_churn
GROUP BY isactivemember
ORDER BY churn_pct DESC


SELECT numofproducts, COUNT(*) AS clients, SUM(exited) AS churned, ROUND(AVG(exited) *100, 2)
AS churn_pct
FROM public.bank_churn
GROUP BY numofproducts
ORDER BY churn_pct DESC


SELECT gender, COUNT(*) AS clients, SUM(exited) AS churned, ROUND(AVG(exited) *100, 2)
AS churn_pct
FROM public.bank_churn
GROUP BY gender
ORDER BY churn_pct DESC


SELECT geography, COUNT(*) AS clients, SUM(exited) AS churned, ROUND(AVG(exited) *100, 2)
AS churn_pct
FROM public.bank_churn
GROUP BY geography
ORDER BY churn_pct DESC


SELECT COUNT(*) AS total_clients, SUM(exited) AS churned_clients, ROUND(AVG(exited) * 100, 2)
	AS churn_pct
FROM public.bank_churn;


SELECT COUNT(*)
FROM public.bank_churn;




