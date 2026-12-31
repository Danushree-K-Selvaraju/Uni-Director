
# Uni Director — Database Normalization

## 1. Objective

Uni Director uses relational database normalization to
reduce data redundancy, improve data consistency and
maintain referential integrity.

The initial database design targets Third Normal Form
(3NF), with stricter normalization where appropriate.

## 2. Database Anomalies

The database design aims to prevent:

- Insertion anomalies
- Update anomalies
- Deletion anomalies
- Unnecessary data duplication
- Inconsistent academic records

## 3. First Normal Form (1NF)

Repeating groups of relational records are represented
using separate tables.

Examples:

- Individual assessments are stored in assessments.
- Grade mappings are stored in grade_rules.
- Topic dependencies are stored in topic_prerequisites.
- Outcome mappings are stored in course_outcome_topics.

## 4. Second Normal Form (2NF)

Non-key attributes must depend on the complete
candidate key.

Junction tables use composite primary keys.

### Topic Prerequisites

Primary key:

(topic_id, prerequisite_topic_id)

### Course Outcome Topics

Primary key:

(outcome_id, topic_id)

Entity descriptions are stored in their respective
entity tables rather than duplicated in junction tables.

## 5. Third Normal Form (3NF)

Inappropriate transitive dependencies are removed
through separation of related entities.

Examples:

- University information belongs to universities.
- Programme information belongs to programmes.
- Student information belongs to students.
- Course information belongs to courses.
- Assessment information belongs to assessments.
- Grading configuration belongs to grading_systems.

Related information is retrieved through foreign keys
and JOIN operations.

## 6. Derived Academic Information

Calculated GPA and CGPA are derived from academic
records using the existing Python calculation engines.

Calculated values should not be stored as authoritative
academic records.

Officially reported GPA may be stored independently
from calculated GPA.

Target CGPA is stored as a student-defined academic goal.

## 7. Python Model Integration

Python models may contain lists and derived attributes
that do not directly correspond to database columns.

The repository layer will translate between Python
objects and normalized relational records.

Examples:

- GradingSystem.grades maps to grade_rules.
- Topic.prerequisite_topic_ids maps to topic_prerequisites.
- CourseOutcome.associated_topic_ids maps to
  course_outcome_topics.

## 8. Controlled Exceptions

PostgreSQL arrays may be used for simple topic keywords
that do not require independent entity relationships.

Any future denormalization must have a documented
performance or functional justification.

Derived data must have an appropriate synchronization
or invalidation strategy if cached.

## 9. Pending Design Improvements

- Explicit grading configuration references
- Grading configuration versioning
- Authoritative grading scale selection
- Shared institutional data ownership
- Course retake representation
- Historical academic record preservation
- Database constraints and authorization

## 10. Design Status

Phase: 8.3.3 — Database Normalization

Status: Conceptual normalization design

Permanent database tables have not yet been implemented.
