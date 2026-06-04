WITH earlier_study AS (
select effdate,effseq,seq,major,enrolled.emplid_id,name,taken_at from dummy_study s
JOIN(
select e.emplid_id, c.name, MAX(t.date) as taken_at FROM dummy_enrollment e
JOIN dummy_offering o ON e.offering_id = o.id
JOIN dummy_course c ON o.course_id = c.id
JOIN dummy_term t on t.id = o.term_id
where c.name='ECON5804' AND t.name='1262'
GROUP BY e.emplid_id, c.name
) enrolled ON s.emplid_id = enrolled.emplid_id WHERE s.effdate <= enrolled.taken_at
)
--select * from earlier_study JOIN(
	select * from earlier_study esa JOIN ( --esa.emplid_id, MAX(esa.effseq) as maxeffseq
		select es.emplid_id, MAX(effdate) as maxeffdate from earlier_study es GROUP BY es.emplid_id
	) as effdategroup ON esa.effdate = effdategroup.maxeffdate AND esa.emplid_id = effdategroup.emplid_id
--	GROUP BY esa.emplid_id
--	) as effseqgroup ON earlier_study.emplid_id = effseqgroup.emplid_id AND earlier_study.effdate = effseqgroup.maxeffdate
	;