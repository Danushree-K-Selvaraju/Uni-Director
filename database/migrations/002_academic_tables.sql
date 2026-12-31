
BEGIN;

CREATE TABLE public.students (
    student_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    auth_user_id UUID NOT NULL UNIQUE
        REFERENCES auth.users(id)
        ON DELETE CASCADE,
    full_name TEXT NOT NULL CHECK (btrim(full_name) <> ''),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE public.academic_profiles (
    profile_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    student_id UUID NOT NULL
        REFERENCES public.students(student_id)
        ON DELETE CASCADE,
    programme_id UUID NOT NULL
        REFERENCES public.programmes(programme_id)
        ON DELETE RESTRICT,
    grading_system_id UUID
        REFERENCES public.grading_systems(grading_system_id)
        ON DELETE RESTRICT,
    admission_year INTEGER NOT NULL
        CHECK (admission_year > 0),
    current_semester INTEGER NOT NULL
        CHECK (current_semester > 0),
    maximum_grade_point NUMERIC
        CHECK (
            maximum_grade_point > 0
            AND maximum_grade_point < 'Infinity'::NUMERIC
        ),
    target_cgpa NUMERIC
        CHECK (
            target_cgpa >= 0
            AND target_cgpa < 'Infinity'::NUMERIC
        ),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CHECK (
        maximum_grade_point IS NULL
        OR target_cgpa IS NULL
        OR target_cgpa <= maximum_grade_point
    )
);

CREATE TABLE public.semesters (
    semester_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    profile_id UUID NOT NULL
        REFERENCES public.academic_profiles(profile_id)
        ON DELETE CASCADE,
    semester_number INTEGER NOT NULL
        CHECK (semester_number > 0),
    academic_year TEXT,
    status TEXT NOT NULL DEFAULT 'upcoming'
        CHECK (
            status IN (
                'upcoming',
                'in_progress',
                'completed',
                'on_hold'
            )
        ),
    reported_gpa NUMERIC
        CHECK (
            reported_gpa >= 0
            AND reported_gpa < 'Infinity'::NUMERIC
        ),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    UNIQUE (profile_id, semester_number)
);

CREATE TABLE public.courses (
    course_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    semester_id UUID NOT NULL
        REFERENCES public.semesters(semester_id)
        ON DELETE CASCADE,
    course_name TEXT NOT NULL
        CHECK (btrim(course_name) <> ''),
    course_code TEXT,
    credits NUMERIC
        CHECK (credits >= 0 AND credits < 'Infinity'::NUMERIC),
    category TEXT,
    status TEXT NOT NULL DEFAULT 'upcoming'
        CHECK (
            status IN (
                'upcoming',
                'in_progress',
                'completed',
                'withdrawn'
            )
        ),
    letter_grade TEXT,
    grade_points NUMERIC
        CHECK (
            grade_points >= 0
            AND grade_points < 'Infinity'::NUMERIC
        ),
    include_in_gpa BOOLEAN,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE UNIQUE INDEX unique_course_code_per_semester
ON public.courses (
    semester_id,
    lower(btrim(course_code))
)
WHERE course_code IS NOT NULL
AND btrim(course_code) <> '';

CREATE TABLE public.assessments (
    assessment_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    course_id UUID NOT NULL
        REFERENCES public.courses(course_id)
        ON DELETE CASCADE,
    name TEXT NOT NULL CHECK (btrim(name) <> ''),
    maximum_marks NUMERIC
        CHECK (
            maximum_marks > 0
            AND maximum_marks < 'Infinity'::NUMERIC
        ),
    obtained_marks NUMERIC
        CHECK (
            obtained_marks >= 0
            AND obtained_marks < 'Infinity'::NUMERIC
        ),
    weightage NUMERIC
        CHECK (weightage BETWEEN 0 AND 100),
    assessment_type TEXT,
    scheduled_date DATE,
    status TEXT NOT NULL DEFAULT 'upcoming'
        CHECK (
            status IN (
                'upcoming',
                'awaiting_results',
                'graded',
                'cancelled'
            )
        ),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CHECK (
        obtained_marks IS NULL
        OR (
            maximum_marks IS NOT NULL
            AND obtained_marks <= maximum_marks
        )
    ),

    CHECK (
        (status = 'graded' AND obtained_marks IS NOT NULL)
        OR
        (status <> 'graded' AND obtained_marks IS NULL)
    )
);

ALTER TABLE public.students ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.academic_profiles ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.semesters ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.courses ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.assessments ENABLE ROW LEVEL SECURITY;

REVOKE ALL ON TABLE
    public.students,
    public.academic_profiles,
    public.semesters,
    public.courses,
    public.assessments
FROM PUBLIC, anon, authenticated;

COMMIT;
