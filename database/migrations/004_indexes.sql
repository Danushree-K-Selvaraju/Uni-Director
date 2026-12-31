
BEGIN;

CREATE INDEX idx_programmes_university
ON public.programmes(university_id);

CREATE INDEX idx_grading_systems_university
ON public.grading_systems(university_id);

CREATE INDEX idx_grading_systems_programme
ON public.grading_systems(programme_id);

CREATE INDEX idx_profiles_student
ON public.academic_profiles(student_id);

CREATE INDEX idx_profiles_programme
ON public.academic_profiles(programme_id);

CREATE INDEX idx_profiles_grading_system
ON public.academic_profiles(grading_system_id);

CREATE INDEX idx_courses_semester
ON public.courses(semester_id);

CREATE INDEX idx_assessments_course
ON public.assessments(course_id);

CREATE INDEX idx_documents_profile
ON public.syllabus_documents(profile_id);

CREATE INDEX idx_topics_unit
ON public.topics(unit_id);

CREATE INDEX idx_topics_parent
ON public.topics(parent_topic_id);

CREATE INDEX idx_units_source_document
ON public.syllabus_units(source_document_id);

CREATE INDEX idx_topics_source_document
ON public.topics(source_document_id);

CREATE INDEX idx_outcomes_source_document
ON public.course_outcomes(source_document_id);

CREATE INDEX idx_prerequisites_reverse
ON public.topic_prerequisites(prerequisite_topic_id);

CREATE INDEX idx_outcome_topics_reverse
ON public.course_outcome_topics(topic_id);

CREATE OR REPLACE FUNCTION public.set_updated_at()
RETURNS TRIGGER
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$;

CREATE TRIGGER students_updated_at
BEFORE UPDATE ON public.students
FOR EACH ROW
EXECUTE FUNCTION public.set_updated_at();

CREATE TRIGGER profiles_updated_at
BEFORE UPDATE ON public.academic_profiles
FOR EACH ROW
EXECUTE FUNCTION public.set_updated_at();

CREATE TRIGGER semesters_updated_at
BEFORE UPDATE ON public.semesters
FOR EACH ROW
EXECUTE FUNCTION public.set_updated_at();

CREATE TRIGGER courses_updated_at
BEFORE UPDATE ON public.courses
FOR EACH ROW
EXECUTE FUNCTION public.set_updated_at();

CREATE TRIGGER assessments_updated_at
BEFORE UPDATE ON public.assessments
FOR EACH ROW
EXECUTE FUNCTION public.set_updated_at();

CREATE TRIGGER documents_updated_at
BEFORE UPDATE ON public.syllabus_documents
FOR EACH ROW
EXECUTE FUNCTION public.set_updated_at();

COMMIT;
