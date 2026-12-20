# Uni Director — System Architecture

## 1. Overview

Uni Director follows a modular software architecture in which each component has a clearly defined responsibility.

The architecture is designed to support maintainability, scalability, independent testing, and future feature integration.

The system separates academic calculations, data representation, data storage, syllabus processing, artificial intelligence, and user interaction into individual modules.

> **Development Status:** Active Development
>
> This document describes the intended system architecture. Some components are currently under development, while others are planned for future implementation.

---

## 2. Architectural Objectives

- Maintain a modular and organized codebase.
- Support multiple universities and academic regulations.
- Avoid hard-coded course credits and grading systems.
- Ensure accurate and transparent academic calculations.
- Enable independent development and testing of components.
- Support future web and mobile applications.
- Protect student academic information.
- Simplify future feature integration.

---

## 3. High-Level System Architecture

```mermaid
flowchart TD
    A[Student] --> B[Web Application]
    B --> C[Application Backend]

    C --> D[Academic Engine]
    C --> E[Syllabus Processor]
    C --> F[AI Learning Assistant]
    C --> G[Database]

    D --> H[Academic Models]
    E --> H
    G --> H

    E --> F
    D --> F
```

### System Components

| Component | Responsibility |
|---|---|
| Student | Provides academic information and interacts with the application |
| Web Application | Provides the user interface |
| Application Backend | Coordinates application functionality |
| Academic Engine | Performs academic calculations and validation |
| Academic Models | Defines structured academic data |
| Database | Stores and retrieves academic records |
| Syllabus Processor | Extracts and organizes syllabus information |
| AI Learning Assistant | Provides personalized learning assistance |

---

## 4. Directory Structure

```text
Uni-Director/
│
├── app/
├── core/
├── models/
├── database/
├── syllabus/
├── ai/
├── sample_data/
├── tests/
├── Docs/
│
├── README.md
├── requirements.txt
├── .gitignore
└── CHANGELOG.md
```

---

## 5. Module Responsibilities

### 5.1 `app/`

**Purpose:** Application interface and integration.

This module will manage user interaction and coordinate communication between different components of the system.

#### Responsibilities

- Application initialization
- User interface management
- Student dashboard
- Navigation and routing
- Form handling
- User input collection
- Backend integration
- Academic result presentation
- Performance visualization

#### Development Status

Planned for a future development phase.

---

### 5.2 `core/`

**Purpose:** Academic calculations and business logic.

This module contains the fundamental academic logic of Uni Director. It is designed to operate independently of the user interface, database, and AI components.

#### Responsibilities

- GPA calculation
- Cumulative CGPA calculation
- Target CGPA calculation
- Required marks prediction
- Grade point mapping
- Academic input validation
- Academic relationship validation
- Credit-based calculations
- Academic goal feasibility analysis

#### Module Structure

| File | Responsibility |
|---|---|
| `cgpa_calculator.py` | Credit-weighted GPA calculation |
| `cumulative_cgpa.py` | Cumulative CGPA calculation |
| `target_cgpa.py` | Target CGPA planning |
| `marks_predictor.py` | Required marks calculation |
| `grade_system.py` | Configurable grade mappings |
| `validators.py` | General input validation |
| `academic_validator.py` | Academic relationship validation |

#### Development Status

Under active development.

---

### 5.3 `models/`

**Purpose:** Academic data representation.

This module defines the structures used to represent academic entities and their associated information.

#### Responsibilities

- University representation
- Programme representation
- Student information
- Academic profiles
- Semester representation
- Course representation
- Assessment records
- Grading configurations
- Syllabus documents
- Syllabus units
- Learning topics
- Course outcomes

#### Module Structure

| File | Responsibility |
|---|---|
| `university.py` | University information |
| `programme.py` | Academic programme information |
| `student.py` | Student information |
| `academic_profile.py` | Student academic configuration |
| `semester.py` | Semester information |
| `course.py` | Course information |
| `assessment.py` | Assessment records |
| `grading_system.py` | Grading policy representation |
| `syllabus_document.py` | Syllabus document information |
| `syllabus_unit.py` | Syllabus unit representation |
| `topic.py` | Individual learning topics |
| `course_outcome.py` | Expected learning outcomes |

The models layer provides structured academic information for calculations, validation, storage, and future application features.

#### Development Status

Under active development.

---

### 5.4 `database/`

**Purpose:** Persistent data storage and retrieval.

This module will manage the storage and retrieval of student academic information.

#### Responsibilities

- Database connection management
- Database schema creation
- Student record management
- University and programme storage
- Semester and course storage
- Assessment record storage
- Grading configuration storage
- Academic history management
- Data modification and deletion
- Data integrity management

#### Development Status

Planned for a future development phase.

---

### 5.5 `syllabus/`

**Purpose:** Syllabus document processing and information extraction.

This module will process university syllabus documents and convert extracted information into structured academic data.

#### Responsibilities

- PDF document processing
- Text extraction
- Course identification
- Course code extraction
- Credit extraction
- Unit identification
- Topic extraction
- Course outcome extraction
- Syllabus organization
- Extracted data validation
- Manual verification and correction

#### Development Status

Planned for a future development phase.

---

### 5.6 `ai/`

**Purpose:** Intelligent academic and learning assistance.

This module will provide personalized learning support using artificial intelligence.

#### Responsibilities

- Large Language Model integration
- Prompt management
- Syllabus-based question answering
- Concept explanations
- Practice question generation
- Revision material generation
- Personalized study recommendations
- Learning resource recommendations
- Context-aware academic assistance

AI-generated recommendations will remain separate from mathematical academic calculations to maintain accuracy and reliability.

#### Development Status

Planned for a future development phase.

---

### 5.7 `sample_data/`

**Purpose:** Demonstration and development support.

This module contains sample academic information and demonstration scripts used during development.

#### Responsibilities

- Sample university records
- Sample student profiles
- Sample semester information
- Sample courses
- Sample assessments
- Sample grading systems
- Sample syllabus structures
- Academic model demonstrations
- Validation demonstrations

All demonstration records should contain fictional data to protect student privacy.

#### Development Status

Under active development.

---

### 5.8 `tests/`

**Purpose:** Automated testing and quality assurance.

This module verifies the correctness and reliability of individual system components.

#### Responsibilities

- Unit testing
- Academic calculation verification
- Input validation testing
- Academic model testing
- Boundary value testing
- Invalid input testing
- Academic relationship testing
- Regression testing
- Future integration testing

#### Testing Framework

Python's built-in `unittest` framework.

#### Running All Tests

```bash
python -m unittest discover -s tests -v
```

#### Development Status

Under active development.

---

## 6. Academic Data Relationships

The following diagram represents the intended logical relationships between academic entities.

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

    B --> K[Grading System]
    B --> L[Syllabus Document]
    L --> I
```

### Relationship Overview

| Entity | Associated Entity | Relationship |
|---|---|---|
| University | Programme | One-to-Many |
| Programme | Academic Profile | One-to-Many |
| Student | Academic Profile | One-to-Many |
| Academic Profile | Semester | One-to-Many |
| Semester | Course | One-to-Many |
| Course | Assessment | One-to-Many |
| Course | Course Outcome | One-to-Many |
| Course | Syllabus Unit | One-to-Many |
| Syllabus Unit | Topic | One-to-Many |

These relationships represent the proposed logical structure and may evolve during database design.

---

## 7. Academic Calculation Workflow

The academic calculation engine processes student-provided information using configurable academic rules.

```mermaid
flowchart TD
    A[Student Input] --> B[Input Validation]
    B --> C{Valid Input?}

    C -->|No| D[Display Validation Error]
    D --> A

    C -->|Yes| E[Academic Data Processing]
    E --> F[Apply Grading Rules]
    F --> G[Calculate Grade Points]
    G --> H[Calculate SGPA]
    H --> I[Calculate CGPA]
    I --> J[Academic Performance Analysis]
    J --> K[Display Results]
```

### Calculation Principles

- Course credits must remain configurable.
- Grade points must follow the applicable grading policy.
- Assessment weightages must remain configurable.
- Invalid academic inputs must be rejected.
- Calculations must remain reproducible.
- Intermediate rounding should be minimized.
- Academic targets must be checked for feasibility.

---

## 8. Syllabus Processing Workflow

The syllabus processing module will convert uploaded university documents into structured academic information.

```mermaid
flowchart TD
    A[Upload Syllabus PDF] --> B[Extract Text]
    B --> C[Identify Courses]
    C --> D[Extract Credits]
    D --> E[Identify Units]
    E --> F[Extract Topics]
    F --> G[Extract Course Outcomes]
    G --> H[Validate Extracted Information]
    H --> I[Student Verification]
    I --> J{Information Correct?}

    J -->|No| K[Manual Correction]
    K --> H

    J -->|Yes| L[Create Academic Models]
    L --> M[Store Academic Information]
```

Student verification will allow incorrect or incomplete extracted information to be corrected before storage.

---

## 9. AI Learning Assistant Workflow

The AI learning assistant will use relevant academic context to provide personalized learning support.

```mermaid
flowchart TD
    A[Student Query] --> B[Identify Learning Context]
    B --> C[Retrieve Relevant Syllabus]
    C --> D[Prepare Prompt]
    D --> E[Language Model]
    E --> F[Generate Response]
    F --> G[Response Checks]
    G --> H[Display Learning Assistance]
```

### AI Design Guidelines

- Use relevant syllabus information.
- Minimize unnecessary access to personal academic data.
- Clearly communicate uncertainty.
- Support educational explanations.
- Avoid fabricating academic regulations.
- Keep official academic calculations deterministic.
- Evaluate generated responses for relevance and accuracy.

---

## 10. Module Dependencies

The following table describes the intended dependency structure.

| Module | Intended Dependencies |
|---|---|
| `app/` | Application services, core, models, database, syllabus and AI |
| `core/` | Academic models and validation utilities |
| `models/` | Python standard library and independent validation utilities |
| `database/` | Academic models and database libraries |
| `syllabus/` | Academic models and document processing libraries |
| `ai/` | Verified academic context and AI service integrations |
| `sample_data/` | Academic models and core functionality |
| `tests/` | Individual modules being tested |

### Dependency Rules

- Avoid circular imports.
- Keep academic calculations independent of the user interface.
- Keep data models independent of database implementation.
- Keep AI functionality independent of core mathematical calculations.
- Avoid dependencies on demonstration data in production modules.
- Keep testing code separate from production functionality.

---

## 11. Architectural Principles

### 11.1 Modularity

Each module should perform a clearly defined responsibility and support independent development and testing.

### 11.2 Configurability

University-specific grading policies, course credits, assessment weightages, and academic structures should be configurable.

### 11.3 Separation of Concerns

Academic calculations, data representation, storage, user interaction, and artificial intelligence should remain logically independent.

### 11.4 Accuracy

Academic calculations should produce consistent, transparent, and mathematically verifiable results.

### 11.5 Reusability

Common functionality should be implemented through reusable functions, classes, and utilities.

### 11.6 Maintainability

The codebase should follow consistent naming conventions, documentation practices, and organized directory structures.

### 11.7 Scalability

The architecture should accommodate additional universities, academic regulations, courses, and learning features.

### 11.8 Privacy and Security

Student academic information should be handled responsibly.

The repository must exclude:

- Personal academic records
- Passwords
- API keys
- Authentication credentials
- Environment secrets
- Private database files

### 11.9 Testability

Individual components should support automated testing without requiring the entire application to run.

### 11.10 Extensibility

New functionality should be introduced with minimal disruption to existing modules.

---

## 12. Technology Stack

### Current Technologies

| Technology | Purpose |
|---|---|
| Python | Core application development |
| unittest | Automated testing |
| Git | Version control |
| GitHub | Repository management |
| Markdown | Technical documentation |
| Mermaid | Architecture diagrams |

### Planned Technologies

| Technology Category | Purpose |
|---|---|
| Web Framework | Web application development |
| Database Management System | Persistent data storage |
| PDF Processing Library | Syllabus extraction |
| Data Visualization Library | Academic performance visualization |
| Large Language Model | Intelligent learning assistance |

Specific technologies will be selected based on project requirements and implementation feasibility.

---

## 13. Development Strategy

| Phase | Development Focus | Status |
|---|---|---|
| Phase 1 | Project planning and requirements | Completed |
| Phase 2 | Core academic engine and data models | In Progress |
| Phase 3 | Academic planning and analytics | Planned |
| Phase 4 | Database integration | Planned |
| Phase 5 | Syllabus processing | Planned |
| Phase 6 | Web application development | Planned |
| Phase 7 | AI learning assistant | Planned |
| Phase 8 | Testing and deployment | Planned |
| Phase 9 | Future expansion | Planned |

Testing and documentation will continue throughout all development phases.

---

## 14. Related Documentation

- [Project Overview](../README.md)
- [Development Roadmap](ROADMAP.md)
- [Development Log](DEVELOPMENT_LOG.md)
- [Feature Specifications](FEATURES.md)
- [Code Structure](CODE_STRUCTURE.md)

---

## 15. Architecture Evolution

This architecture represents the current design direction of Uni Director.

The system will evolve as development progresses, technical requirements change, and additional academic features are introduced.

Significant architectural changes will be documented in this file and recorded in the development log.
