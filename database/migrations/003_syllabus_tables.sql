
BEGIN;

CREATE TABLE public.syllabus_documents (
    document_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    profile_id UUID NOT NULL
        REFERENCES public.academic_profiles(profile_id)
        ON DELETE CASCADE,
    original_filename TEXT NOT NULL
        CHECK (btrim(original_filename) <> ''),
    storage_path TEXT,
    document_type TEXT NOT NULL DEFAULT 'syllabus',
    file_size_bytes BIGINT CHECK (file_size_bytes > 0),
    file_hash TEXT
        CHECK (file_hash ~ '^[a-f0-9]{64}$'),
    total_pages INTEGER CHECK (total_pages > 0),
    extracted_text TEXT,
    extraction_status TEXT NOT NULL DEFAULT 'uploaded'
        CHECK (
            extraction_status IN (
                'uploaded',
                'processing',
                'extracted',
                'failed'
            )
        ),
    verification_status TEXT NOT NULL DEFAULT 'pending_review'
        CHECK (
            verification_status IN (
                'pending_review',
                'verified',
                'needs_correction'
            )
        ),
    error_message TEXT,
    uploaded_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CHECK (
        extraction_status <> 'extracted'
        OR (
            extracted_text IS NOT NULL
            AND btrim(extracted_text) <> ''
            AND total_pages IS NOT NULL
        )
    ),

    CHECK (
        extraction_status = 'extracted'
        OR extracted_text IS NULL
    ),

    CHECK (
        extraction_status = 'extracted'
        OR verification_status = 'pending_review'
    ),

    CHECK (
        (extraction_status = 'failed'
            AND COALESCE(btrim(error_message), '') <> '')
        OR
        (extraction_status <> 'failed'
            AND error_message IS NULL)
    )
);

CREATE TABLE public.syllabus_units (
    unit_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    course_id UUID NOT NULL
        REFERENCES public.courses(course_id)
        ON DELETE CASCADE,
    unit_number INTEGER NOT NULL CHECK (unit_number > 0),
    unit_label TEXT,
    title TEXT NOT NULL CHECK (btrim(title) <> ''),
    description TEXT,
    teaching_hours NUMERIC
        CHECK (
            teaching_hours >= 0
            AND teaching_hours < 'Infinity'::NUMERIC
        ),
    source_document_id UUID
        REFERENCES public.syllabus_documents(document_id)
        ON DELETE RESTRICT,
    source_page_start INTEGER CHECK (source_page_start > 0),
    source_page_end INTEGER CHECK (source_page_end > 0),
    is_verified BOOLEAN NOT NULL DEFAULT FALSE,

    UNIQUE (course_id, unit_number),

    CHECK (
        (source_page_start IS NULL AND source_page_end IS NULL)
        OR (
            source_document_id IS NOT NULL
            AND source_page_start IS NOT NULL
            AND source_page_end IS NOT NULL
            AND source_page_end >= source_page_start
        )
    )
);

CREATE TABLE public.topics (
    topic_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    unit_id UUID NOT NULL
        REFERENCES public.syllabus_units(unit_id)
        ON DELETE CASCADE,
    parent_topic_id UUID,
    topic_number INTEGER NOT NULL CHECK (topic_number > 0),
    title TEXT NOT NULL CHECK (btrim(title) <> ''),
    description TEXT,
    keywords TEXT[] NOT NULL DEFAULT ARRAY[]::TEXT[],
    source_document_id UUID
        REFERENCES public.syllabus_documents(document_id)
        ON DELETE RESTRICT,
    source_page_start INTEGER CHECK (source_page_start > 0),
    source_page_end INTEGER CHECK (source_page_end > 0),
    is_verified BOOLEAN NOT NULL DEFAULT FALSE,

    UNIQUE (topic_id, unit_id),

    FOREIGN KEY (parent_topic_id, unit_id)
        REFERENCES public.topics(topic_id, unit_id)
        ON DELETE CASCADE,

    CHECK (
        parent_topic_id IS NULL
        OR parent_topic_id <> topic_id
    ),

    CHECK (
        (source_page_start IS NULL AND source_page_end IS NULL)
        OR (
            source_document_id IS NOT NULL
            AND source_page_start IS NOT NULL
            AND source_page_end IS NOT NULL
            AND source_page_end >= source_page_start
        )
    )
);

CREATE UNIQUE INDEX unique_root_topic_number
ON public.topics (unit_id, topic_number)
WHERE parent_topic_id IS NULL;

CREATE UNIQUE INDEX unique_child_topic_number
ON public.topics (unit_id, parent_topic_id, topic_number)
WHERE parent_topic_id IS NOT NULL;

CREATE TABLE public.course_outcomes (
    outcome_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    course_id UUID NOT NULL
        REFERENCES public.courses(course_id)
        ON DELETE CASCADE,
    outcome_code TEXT NOT NULL
        CHECK (btrim(outcome_code) <> ''),
    outcome_number INTEGER NOT NULL
        CHECK (outcome_number > 0),
    description TEXT NOT NULL
        CHECK (btrim(description) <> ''),
    cognitive_level TEXT,
    source_document_id UUID
        REFERENCES public.syllabus_documents(document_id)
        ON DELETE RESTRICT,
    source_page_start INTEGER CHECK (source_page_start > 0),
    source_page_end INTEGER CHECK (source_page_end > 0),
    is_verified BOOLEAN NOT NULL DEFAULT FALSE,

    UNIQUE (course_id, outcome_number),

    CHECK (
        (source_page_start IS NULL AND source_page_end IS NULL)
        OR (
            source_document_id IS NOT NULL
            AND source_page_start IS NOT NULL
            AND source_page_end IS NOT NULL
            AND source_page_end >= source_page_start
        )
    )
);

CREATE UNIQUE INDEX unique_course_outcome_code
ON public.course_outcomes (
    course_id,
    lower(btrim(outcome_code))
);

CREATE TABLE public.topic_prerequisites (
    topic_id UUID NOT NULL
        REFERENCES public.topics(topic_id)
        ON DELETE CASCADE,
    prerequisite_topic_id UUID NOT NULL
        REFERENCES public.topics(topic_id)
        ON DELETE CASCADE,

    PRIMARY KEY (topic_id, prerequisite_topic_id),

    CHECK (topic_id <> prerequisite_topic_id)
);

CREATE TABLE public.course_outcome_topics (
    outcome_id UUID NOT NULL
        REFERENCES public.course_outcomes(outcome_id)
        ON DELETE CASCADE,
    topic_id UUID NOT NULL
        REFERENCES public.topics(topic_id)
        ON DELETE CASCADE,

    PRIMARY KEY (outcome_id, topic_id)
);

ALTER TABLE public.syllabus_documents ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.syllabus_units ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.topics ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.course_outcomes ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.topic_prerequisites ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.course_outcome_topics ENABLE ROW LEVEL SECURITY;

REVOKE ALL ON TABLE
    public.syllabus_documents,
    public.syllabus_units,
    public.topics,
    public.course_outcomes,
    public.topic_prerequisites,
    public.course_outcome_topics
FROM PUBLIC, anon, authenticated;

COMMIT;
