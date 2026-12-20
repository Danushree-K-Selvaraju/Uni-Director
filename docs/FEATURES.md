# Uni Director — Feature Specifications

This document describes the intended functionality of
Uni Director.

The features described below represent the product scope
and may evolve during development.

---

## 1. Academic Profile Management

Students will be able to configure their academic profile
according to their university and degree requirements.

### Capabilities

- University selection
- Degree and branch configuration
- Semester configuration
- Academic regulation configuration
- Target CGPA configuration

## 2. Course Management

Students will be able to manage courses across semesters.

### Capabilities

- Add, edit, and remove courses
- Configure course codes
- Configure course credits
- Assign courses to semesters
- Identify graded and non-graded courses

## 3. Assessment Management

Students will be able to record and monitor their
assessment performance.

### Capabilities

- Configure assessment components
- Enter obtained and maximum marks
- Configure assessment weightages
- Calculate weighted scores
- Track pending assessments
- Validate marks and weightages

## 4. Academic Calculation Engine

The calculation engine will process academic records
according to the configured grading policies.

### Capabilities

- Weighted marks calculation
- Grade determination
- Grade point calculation
- SGPA calculation
- CGPA calculation
- Credit-based performance analysis

## 5. Target CGPA Planner

Students will be able to set long-term academic goals
and determine the performance required to achieve them.

### Example

A student with a current CGPA of 8.5 wishes to graduate
with a CGPA of 9.2.

The application will use completed credits, remaining
credits, and the configured grading scale to calculate
the required future performance.

### Capabilities

- Required average grade point calculation
- Semester-wise target planning
- Goal feasibility analysis
- Alternative academic scenarios

## 6. What-If Simulator

Students will be able to explore hypothetical academic
outcomes without modifying their actual academic records.

### Example Questions

- What happens if I score an A in Mathematics?
- How will a lower grade affect my CGPA?
- What SGPA do I need next semester?
- Is my graduation CGPA target still achievable?

## 7. Syllabus Processing

Students will be able to upload university syllabus PDFs
and organize academic information.

### Capabilities

- PDF text extraction
- Course identification
- Credit identification
- Course outcome extraction
- Unit and topic organization
- Manual correction of extracted data

## 8. AI Learning Assistant

An AI-powered assistant will provide academic support
based on the student's syllabus and learning requirements.

### Capabilities

- Explain academic concepts
- Answer syllabus-related questions
- Generate practice questions
- Generate revision material
- Recommend topics for improvement

## 9. Academic Dashboard

A centralized dashboard will provide an overview of
academic progress.

### Capabilities

- Current CGPA
- Semester-wise SGPA
- Course-wise performance
- Target progress
- Performance trends
- Syllabus completion progress

## 10. Personalized Academic Recommendations

The system will identify areas where additional academic
effort may improve student outcomes.

### Capabilities

- Identify academically challenging courses
- Analyze the impact of course credits
- Prioritize subjects
- Recommend achievable academic targets
- Suggest areas for revision

---

## Feature Development Philosophy

Academic calculations will use deterministic mathematical
logic and configured university policies.

AI-generated recommendations will remain separate from
official academic calculations to maintain accuracy and
transparency.
