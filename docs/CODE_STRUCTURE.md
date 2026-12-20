# Uni Director — Code Structure

## Overview

This document describes the organization of the Uni Director
codebase, the responsibilities of individual Python modules,
and the relationships between different components.

The project follows a modular architecture to support
maintainability, scalability, independent testing, and future
feature development.

This document covers the development structure, including
modules that may still be under development or awaiting
publication.

---

## Table of Contents

1. [Directory Overview](#1-directory-overview)
2. [Core Academic Engine](#2-core-academic-engine)
3. [Data Models](#3-data-models)
4. [Sample Data](#4-sample-data)
5. [Testing](#5-testing)
6. [Application Layer](#6-application-layer)
7. [Database Layer](#7-database-layer)
8. [Syllabus Processing](#8-syllabus-processing)
9. [Artificial Intelligence](#9-artificial-intelligence)
10. [Module Relationships](#10-module-relationships)
11. [Root Files](#11-root-files)
12. [Development Conventions](#12-development-conventions)

---

## 1. Directory Overview

| Directory | Responsibility |
|---|---|
| core/ | Academic calculations and validation |
| models/ | Academic data structures |
| sample_data/ | Demonstrations and sample records |
| tests/ | Automated testing |
| app/ | Application interface and integration |
| database/ | Persistent data storage |
| syllabus/ | Syllabus document processing |
| ai/ | Intelligent learning assistance |
| docs/ | Project documentation |

---

## 2. Core Academic Engine

Directory: `core/`

The core directory contains academic calculations, validation
logic, and academic planning functionality.

These modules are designed to operate independently of the
user interface and database.

### 2.1 cgpa_calculator.py

**Purpose**

Calculate the credit-weighted GPA for a collection of courses.

**Responsibilities**

- Accept course credits and grade points.
- Calculate weighted grade points.
- Calculate total applicable credits.
- Determine the resulting GPA.

**Formula**

GPA = Sum of (Course Credits × Grade Points) / Total Credits

**Principle**

Course credits and grade points must remain configurable.

### 2.2 cumulative_cgpa.py

**Purpose**

Calculate cumulative academic performance across multiple
semesters.

**Responsibilities**

- Process semester-wise academic results.
- Account for different semester credit totals.
- Calculate cumulative weighted grade points.
- Determine overall CGPA.

**Formula**

CGPA = Sum of (SGPA × Semester Credits) / Total Credits

Unrounded academic results should be used where available
to minimize rounding errors.

### 2.3 target_cgpa.py

**Purpose**

Determine the future academic performance required to
achieve a target CGPA.

**Responsibilities**

- Accept current CGPA.
- Process completed and remaining credits.
- Accept target CGPA.
- Calculate the required future average grade point.
- Support goal feasibility analysis.

**Formula**

Required Average =
(Target CGPA × Total Degree Credits
- Current CGPA × Completed Credits)
 / Remaining Credits

### 2.4 marks_predictor.py

**Purpose**

Determine the marks required in remaining assessments
to achieve a specified academic target.

**Responsibilities**

- Process existing assessment marks.
- Consider assessment weightages.
- Determine remaining assessment requirements.
- Identify mathematically achievable targets.

### 2.5 grade_system.py

**Purpose**

Manage configurable grade-to-grade-point mappings.

**Key Functions**

| Function | Responsibility |
|---|---|
| create_grade_system() | Construct a grading system |
| get_grade_points() | Retrieve grade points for a grade |
| get_available_grades() | Retrieve configured grades |

**Design Principle**

Grading policies should be supplied dynamically to support
different university regulations.

### 2.6 validators.py

**Purpose**

Provide reusable input validation functions.

**Key Functions**

| Function | Responsibility |
|---|---|
| validate_number() | Validate numeric input |
| validate_non_negative() | Prevent negative values |
| validate_positive() | Require positive values |
| validate_range() | Check permitted boundaries |
| validate_percentage() | Validate percentage values |
| validate_text() | Validate text input |
| validate_non_empty_list() | Prevent empty collections |
| validate_positive_integer() | Validate positive integers |
| validate_grade_points() | Validate grade point values |

These functions support consistent validation across
multiple modules.

### 2.7 academic_validator.py

**Purpose**

Validate relationships between academic entities.

**Key Functions**

| Function | Responsibility |
|---|---|
| build_lookup() | Create lookup structures |
| validate_programme_relationship() | Validate programme relationships |
| validate_profile_relationship() | Validate academic profile relationships |
| validate_semester_relationship() | Validate semester relationships |
| validate_course_relationship() | Validate course relationships |
| validate_unique_semesters() | Detect duplicate semesters |
| validate_unique_course_codes() | Detect duplicate course codes within the applicable scope |
| validate_academic_structure() | Validate the overall academic structure |

**Example**

A course should reference a valid semester, and a semester
should reference an appropriate academic profile.

---

## 3. Data Models

Directory: `models/`

The models directory defines the structures used to represent
academic information within Uni Director.

### 3.1 university.py

Represents a university or educational institution.

Responsibilities:

- Store university identification details.
- Represent institutional information.
- Support relationships with academic programmes.

### 3.2 programme.py

Represents an academic degree programme.

Responsibilities:

- Represent programme information.
- Associate programmes with universities.
- Support programme-specific academic structures.

### 3.3 student.py

Represents an individual student.

Responsibilities:

- Store student identification details.
- Represent student-specific information.
- Support association with academic profiles.

### 3.4 academic_profile.py

Represents a student's academic configuration.

Responsibilities:

- Associate a student with an academic programme.
- Maintain academic configuration information.
- Support semester-level academic organization.

### 3.5 semester.py

Represents an individual academic semester.

Responsibilities:

- Represent semester information.
- Associate semesters with academic profiles.
- Support semester-wise course organization.

### 3.6 course.py

Represents an individual academic subject.

Responsibilities:

- Represent course codes and names.
- Store configurable course credits.
- Associate courses with semesters.
- Support assessment and syllabus relationships.

### 3.7 assessment.py

Represents an evaluation component of a course.

Examples:

- Assignments
- Quizzes
- Internal examinations
- Laboratory evaluations
- End-semester examinations

Responsibilities:

- Represent assessment information.
- Store maximum and obtained marks.
- Support configurable assessment weightages.
- Associate assessments with courses.

### 3.8 grading_system.py

Represents the structure of an academic grading policy.

Responsibilities:

- Represent grading configurations.
- Support grade and grade-point mappings.
- Accommodate different institutional grading policies.

### 3.9 syllabus_document.py

Represents a syllabus document.

Responsibilities:

- Maintain syllabus document information.
- Support document identification.
- Enable associations with academic information.

### 3.10 syllabus_unit.py

Represents an individual unit or module within a syllabus.

Responsibilities:

- Represent syllabus units.
- Maintain unit-level information.
- Support topic organization.

### 3.11 topic.py

Represents an individual learning topic.

Responsibilities:

- Store topic information.
- Associate topics with syllabus units.
- Support future topic-level learning progress tracking.

### 3.12 course_outcome.py

Represents an expected learning outcome of a course.

Responsibilities:

- Represent course outcome identifiers.
- Store learning outcome descriptions.
- Support future outcome-based learning analysis.

---

## 4. Sample Data

Directory: `sample_data/`

This directory contains demonstration scripts that illustrate
how individual modules and academic models can be used.

All sample records should contain fictional academic data.

| File | Purpose |
|---|---|
| demo_academic_models.py | Demonstrate university and programme models |
| demo_student_profile.py | Demonstrate student and academic profile creation |
| demo_semester_courses.py | Demonstrate semester and course organization |
| demo_assessments.py | Demonstrate assessment records |
| demo_grading_system.py | Demonstrate grading configurations |
| demo_syllabus_document.py | Demonstrate syllabus document creation |
| demo_syllabus_units.py | Demonstrate syllabus unit organization |
| demo_topics.py | Demonstrate topic creation |
| demo_course_outcomes.py | Demonstrate course outcome representation |
| demo_academic_validation.py | Demonstrate academic relationship validation |

### Example Execution

```bash
python -m sample_data.demo_assessments
```

Demonstration scripts help verify usage and illustrate
expected behavior during development.

---

## 5. Testing

Directory: `tests/`

The testing directory contains automated tests written using
Python's unittest framework.

### 5.1 Academic Calculation Tests

| File | Testing Responsibility |
|---|---|
| test_gpa.py | GPA calculations |
| test_cgpa.py | Cumulative CGPA calculations |
| test_target_cgpa.py | Target CGPA calculations |
| test_marks_predictor.py | Required marks calculations |
| test_grade_system.py | Grade mapping functionality |

### 5.2 Validation Tests

| File | Testing Responsibility |
|---|---|
| test_validators.py | General input validation |
| test_academic_validator.py | Academic relationship validation |

### 5.3 Academic Model Tests

| File | Testing Responsibility |
|---|---|
| test_academic_models.py | University and programme models |
| test_student_profile.py | Student and academic profiles |
| test_semester_course.py | Semester and course models |
| test_assessment.py | Assessment records |
| test_grading_system_model.py | Grading system model |

### 5.4 Syllabus Model Tests

| File | Testing Responsibility |
|---|---|
| test_syllabus_document.py | Syllabus document model |
| test_syllabus_unit.py | Syllabus unit model |
| test_topic.py | Topic model |
| test_course_outcome.py | Course outcome model |

### Running All Tests

From the project root directory:

```bash
python -m unittest discover -s tests -v
```

### Running Individual Tests

```bash
python -m unittest tests.test_assessment -v
```

### Testing Objectives

- Verify mathematical accuracy.
- Detect invalid inputs.
- Identify boundary conditions.
- Validate relationships between academic entities.
- Prevent regressions during future development.

---

## 6. Application Layer

Directory: `app/`

**Development Status — Planned**

This directory will contain the application interface and
coordinate interactions between different system components.

Planned responsibilities:

- Application initialization
- User interaction
- Dashboard presentation
- Form handling
- Navigation
- Backend integration
- Academic result presentation

---

## 7. Database Layer

Directory: `database/`

**Development Status — Planned**

This directory will manage persistent academic data.

Planned responsibilities:

- Database connection management
- Database schema creation
- Student record storage
- Course and assessment storage
- Academic history retrieval
- Record modification and deletion
- Data integrity management

---

## 8. Syllabus Processing

Directory: `syllabus/`

**Development Status — Planned**

This directory will contain functionality for processing
university syllabus documents.

Planned responsibilities:

- PDF processing
- Text extraction
- Course identification
- Credit extraction
- Unit extraction
- Topic extraction
- Course outcome extraction
- Extracted information verification

Extracted information will be converted into appropriate
academic models after validation.

---

## 9. Artificial Intelligence

Directory: `ai/`

**Development Status — Planned**

This directory will contain AI-assisted learning functionality.

Planned responsibilities:

- Language model integration
- Prompt management
- Syllabus-based question answering
- Personalized concept explanations
- Practice question generation
- Revision material generation
- Learning recommendations

Academic calculations will remain under the responsibility
of the core academic engine.

---

## 10. Module Relationships

### 10.1 Proposed System Interaction

```mermaid
flowchart TD
    A[Student] --> B[Application]
    B --> C[Core Academic Engine]
    B --> D[Database]
    B --> E[Syllabus Processor]
    B --> F[AI Assistant]
    C --> G[Academic Models]
    D --> G
    E --> G
    F --> E
    H[Automated Tests] --> C
    H --> G
```

### 10.2 Academic Data Relationships

```mermaid
flowchart TD
    A[University] --> B[Programme]
    B --> C[Academic Profile]
    D[Student] --> C
    C --> E[Semester]
    E --> F[Course]
    F --> G[Assessment]
    F --> H[Course Outcome]
    F --> I[Syllabus Unit]
    I --> J[Topic]
```

### 10.3 Module Dependency Guidelines

| Module | Intended Dependencies |
|---|---|
| models | Basic Python utilities and validation |
| core | Academic models and validation utilities |
| database | Academic models |
| syllabus | Document processing tools and models |
| ai | Verified syllabus and academic information |
| app | Application services and academic modules |
| tests | Modules being tested |
| sample_data | Academic models and core functionality |

Circular dependencies should be avoided.

---

## 11. Root Files

### README.md

Provides the project introduction, objectives, planned
features, and development status.

### requirements.txt

Lists external Python dependencies required to run
the application.

### .gitignore

Specifies files and directories excluded from version control.

Examples include:

- Python cache directories
- Virtual environments
- Environment variables
- Local databases
- Personal academic records
- API credentials

### CHANGELOG.md

Records version-specific additions, improvements,
bug fixes, and other significant changes.

### __init__.py

Used within Python package directories to explicitly
define regular Python packages and optionally manage
package-level initialization.

---

## 12. Development Conventions

### Naming Conventions

| Component | Convention |
|---|---|
| Python files | snake_case |
| Functions | snake_case |
| Variables | snake_case |
| Classes | PascalCase |
| Constants | UPPER_CASE |
| Test files | test_module_name.py |
| Demonstration files | demo_module_name.py |

### Development Guidelines

- Keep academic configurations flexible.
- Avoid hard-coded university-specific academic values.
- Maintain separation between data models and calculations.
- Validate external inputs.
- Write reusable functions.
- Maintain meaningful variable names.
- Include docstrings for important classes and functions.
- Write tests alongside new functionality.
- Keep fictional demonstration data separate from real records.
- Update documentation when the code structure changes.

---

## Documentation Maintenance

Each significant addition to the codebase should include
the following information where applicable:

- File name
- Module purpose
- Responsibilities
- Important classes and functions
- Dependencies
- Associated test files
- Usage examples

This document will evolve alongside the implementation
of Uni Director.
