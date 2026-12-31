
# Uni Director — Database Design

## 1. Overview

Uni Director uses PostgreSQL through Supabase for persistent
storage of academic information, grading configurations,
student profiles and structured syllabus data.

The database supports multiple universities and academic
programmes without hardcoding institution-specific subjects,
credits, grades or assessment structures.

## 2. Technology Stack

- Database: PostgreSQL
- Database platform: Supabase
- Authentication: Supabase Auth
- File storage: Supabase Storage
- Application language: Python
- Database integration: Supabase Python SDK
- Version control: Git and GitHub
- Planned deployment: Vercel

## 3. Database Design Principles

- Relational database architecture
- Separation of application logic and persistent storage
- Dynamic academic configurations
- UUID-based application entity identification
- Referential integrity
- Database normalization
- Student-specific data ownership
- Row Level Security
- Private syllabus document storage
- Version-controlled database migrations
- Verified academic and grading information

## 4. Database Modules

### 4.1 Identity Management

- students
- Supabase-managed auth.users

### 4.2 Institutional Management

- universities
- programmes

### 4.3 Academic Management

- academic_profiles
- semesters
- courses
- assessments

### 4.4 Grading Configuration

- grading_systems
- grade_rules

### 4.5 Syllabus Management

- syllabus_documents
- syllabus_units
- topics
- course_outcomes
- topic_prerequisites
- course_outcome_topics

## 5. Application Table Inventory

| Table | Responsibility |
|---|---|
| students | Student application profiles |
| universities | University information |
| programmes | Academic programme information |
| academic_profiles | Student academic configurations |
| semesters | Semester records |
| courses | Individual course records |
| assessments | Assessment structures and marks |
| grading_systems | Grading configurations |
| grade_rules | Letter-grade and grade-point mappings |
| syllabus_documents | Syllabus metadata and extraction status |
| syllabus_units | Course units and chapters |
| topics | Learning topics and subtopics |
| course_outcomes | Expected learning outcomes |
| topic_prerequisites | Topic dependency relationships |
| course_outcome_topics | Outcome-to-topic relationships |

## 6. Application Integration

Python models represent structured academic information.

The repository layer will translate Python objects into
database records and retrieve database records as Python
objects.

Academic calculation engines remain independent of the
database implementation.

## 7. Security Principles

- Authentication is managed by Supabase Auth.
- Application tables do not store user passwords.
- Private student records require authenticated access.
- Row Level Security is enabled when application tables
  are created.
- Access policies must be tested before real student data
  is stored.
- Syllabus documents are stored in private storage.
- Environment credentials are excluded from version control.
- Elevated API keys are restricted to trusted server-side
  administrative operations.

## 8. Future Database Modules

- Personalized study planning
- Learning progress tracking
- Quiz and assessment analytics
- AI learning assistant
- Retrieval-augmented generation
- Learning session management

## 9. Design Status

Current phase: 8.3.1 — Entity Identification

Status: Initial schema proposal

Proposed application tables: 15

Pending design tasks:

- Entity Relationship Diagram
- Relationship cardinality
- Database normalization
- Column definitions and data types
- Primary and foreign key constraints
- Grading configuration versioning
- Data ownership and authorization
- Database indexing
- Migration strategy
- Final schema review
