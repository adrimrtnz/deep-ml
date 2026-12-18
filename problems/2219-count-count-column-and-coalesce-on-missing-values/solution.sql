SELECT
    COALESCE(department, 'Unassigned'),
    COUNT(*) AS headcount,
    COUNT(bonus) AS with_bouns,
    ROUND(AVG(bonus), 2) AS avg_recorded_bonus,
    ROUND(AVG(COALESCE(bonus, 0)), 2) AS avg_bonus_all
FROM employees
GROUP BY department
