# Uni Director — Development Log

This document records the development journey of Uni Director,
including technical decisions, challenges, improvements,
and lessons learned.

Entries are maintained in reverse chronological order,
with the most recent updates appearing first.

---

## December 20, 2026 — Core Academic Engine Development

### Development Focus

Developing the foundational academic logic of Uni Director
using Python.

### Areas of Work

- Academic data modeling
- Course and semester representation
- Assessment management
- Academic calculation logic
- Input validation
- Unit testing

### Technical Decisions

- Keep course credits configurable.
- Avoid hard-coded grading policies.
- Separate academic calculations from the user interface.
- Organize functionality into independent modules.
- Use sample academic data for development and testing.
- Use Python's unittest framework for automated testing.

### Challenges Encountered

- Python module import errors.
- Test discovery and file naming issues.
- Designing flexible academic structures.
- Supporting different assessment patterns.

### Lessons Learned

- The importance of consistent file naming.
- The role of Python packages and modules.
- The importance of testing individual components.
- The benefits of separating application responsibilities.

### Next Steps

- Continue developing academic calculation modules.
- Verify calculation accuracy.
- Expand test coverage.
- Develop academic goal-planning functionality.

---

## December 2026 — Project Initialization

### Objective

Establish the foundation for a personalized academic planning
and AI-assisted learning platform.

### Progress

- Defined the project concept.
- Identified the target audience.
- Established the initial feature requirements.
- Created the GitHub repository.
- Organized the initial local project structure.
- Selected Python for core academic logic.
- Established a web-first development approach.

### Key Decisions

- Initially focus on Amrita Vishwa Vidyapeetham students.
- Allow students to upload their university syllabus.
- Support manual marks entry.
- Build an individual student platform.
- Develop mobile support in a later phase.
- Design the system to accommodate multiple universities.

### Initial Project Modules

- app
- core
- database
- syllabus
- ai
- sample_data
- tests

---

## Documentation Policy

This development log will be updated whenever a significant
feature, improvement, technical decision, or development
milestone is introduced.
