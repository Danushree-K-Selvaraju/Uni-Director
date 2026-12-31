
BEGIN;

GRANT SELECT ON TABLE
    public.universities,
    public.programmes,
    public.grading_systems,
    public.grade_rules
TO authenticated;

CREATE POLICY universities_authenticated_read
ON public.universities
FOR SELECT
TO authenticated
USING (TRUE);

CREATE POLICY programmes_authenticated_read
ON public.programmes
FOR SELECT
TO authenticated
USING (TRUE);

CREATE POLICY grading_systems_authenticated_read
ON public.grading_systems
FOR SELECT
TO authenticated
USING (TRUE);

CREATE POLICY grade_rules_authenticated_read
ON public.grade_rules
FOR SELECT
TO authenticated
USING (TRUE);

GRANT SELECT ON public.students TO authenticated;

GRANT INSERT (auth_user_id, full_name)
ON public.students TO authenticated;

GRANT UPDATE (full_name)
ON public.students TO authenticated;

CREATE POLICY students_select_own
ON public.students
FOR SELECT
TO authenticated
USING (
    auth_user_id = (SELECT auth.uid())
);

CREATE POLICY students_insert_own
ON public.students
FOR INSERT
TO authenticated
WITH CHECK (
    auth_user_id = (SELECT auth.uid())
);

CREATE POLICY students_update_own
ON public.students
FOR UPDATE
TO authenticated
USING (
    auth_user_id = (SELECT auth.uid())
)
WITH CHECK (
    auth_user_id = (SELECT auth.uid())
);

COMMIT;
