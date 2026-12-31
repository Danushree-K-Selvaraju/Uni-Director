
BEGIN;

CREATE TABLE public.universities (
    university_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name TEXT NOT NULL CHECK (btrim(name) <> ''),
    country TEXT NOT NULL CHECK (btrim(country) <> ''),
    campus TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE public.programmes (
    programme_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    university_id UUID NOT NULL
        REFERENCES public.universities(university_id)
        ON DELETE RESTRICT,
    degree TEXT NOT NULL CHECK (btrim(degree) <> ''),
    specialization TEXT NOT NULL
        CHECK (btrim(specialization) <> ''),
    regulation TEXT NOT NULL
        CHECK (btrim(regulation) <> ''),
    total_semesters INTEGER NOT NULL
        CHECK (total_semesters > 0),
    total_credits NUMERIC
        CHECK (total_credits > 0 AND total_credits < 'Infinity'::NUMERIC),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE public.grading_systems (
    grading_system_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    university_id UUID NOT NULL
        REFERENCES public.universities(university_id)
        ON DELETE RESTRICT,
    programme_id UUID
        REFERENCES public.programmes(programme_id)
        ON DELETE RESTRICT,
    regulation TEXT NOT NULL CHECK (btrim(regulation) <> ''),
    version INTEGER NOT NULL DEFAULT 1
        CHECK (version > 0),
    maximum_grade_point NUMERIC NOT NULL
        CHECK (
            maximum_grade_point > 0
            AND maximum_grade_point < 'Infinity'::NUMERIC
        ),
    source_reference TEXT,
    is_verified BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CHECK (
        NOT is_verified
        OR COALESCE(btrim(source_reference), '') <> ''
    )
);

CREATE TABLE public.grade_rules (
    grade_rule_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    grading_system_id UUID NOT NULL
        REFERENCES public.grading_systems(grading_system_id)
        ON DELETE CASCADE,
    letter_grade TEXT NOT NULL
        CHECK (
            btrim(letter_grade) <> ''
            AND letter_grade = upper(btrim(letter_grade))
        ),
    grade_points NUMERIC NOT NULL
        CHECK (
            grade_points >= 0
            AND grade_points < 'Infinity'::NUMERIC
        ),

    UNIQUE (grading_system_id, letter_grade)
);

ALTER TABLE public.universities ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.programmes ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.grading_systems ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.grade_rules ENABLE ROW LEVEL SECURITY;

REVOKE ALL ON TABLE
    public.universities,
    public.programmes,
    public.grading_systems,
    public.grade_rules
FROM PUBLIC, anon, authenticated;

COMMIT;
