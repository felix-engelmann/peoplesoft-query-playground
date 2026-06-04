WITH enrolled AS (
    SELECT
        e.emplid_id,
        MAX(t.date) AS taken_at
    FROM dummy_enrollment e
    JOIN dummy_offering o ON e.offering_id = o.id
    JOIN dummy_course c ON o.course_id = c.id
    JOIN dummy_term t ON t.id = o.term_id
    WHERE c.name = 'ECON5804'
      AND t.name = '1262'
    GROUP BY e.emplid_id
)

SELECT *
FROM (
    SELECT
        s.*,
        e.taken_at,
        ROW_NUMBER() OVER (
            PARTITION BY s.emplid_id
            ORDER BY s.effdate DESC, s.effseq DESC, s.seq ASC
        ) AS rn
    FROM dummy_study s
    JOIN enrolled e
        ON s.emplid_id = e.emplid_id
    WHERE s.effdate <= e.taken_at
) x
WHERE rn = 1;