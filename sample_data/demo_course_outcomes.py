# Uni Director - Course Outcome Demonstration

from models.course import Course
from models.syllabus_unit import SyllabusUnit
from models.topic import Topic
from models.course_outcome import CourseOutcome


# Create sample course

course = Course(
    semester_id="sample-semester-id",
    course_name="Object Oriented Programming",
    course_code="CSE101",
    credits=4
)


# Create syllabus units

unit1 = SyllabusUnit(
    course_id=course.course_id,
    unit_number=1,
    title="Introduction to OOP"
)

unit2 = SyllabusUnit(
    course_id=course.course_id,
    unit_number=2,
    title="Inheritance and Polymorphism"
)


# Create topics

classes = Topic(
    unit_id=unit1.unit_id,
    title="Classes and Objects",
    topic_number=1
)

encapsulation = Topic(
    unit_id=unit1.unit_id,
    title="Encapsulation",
    topic_number=2
)

inheritance = Topic(
    unit_id=unit2.unit_id,
    title="Inheritance",
    topic_number=1
)

polymorphism = Topic(
    unit_id=unit2.unit_id,
    title="Polymorphism",
    topic_number=2
)

overriding = Topic(
    unit_id=unit2.unit_id,
    title="Method Overriding",
    topic_number=3
)


# Store topics

topics = [
    classes,
    encapsulation,
    inheritance,
    polymorphism,
    overriding
]


# Create topic lookup dictionary

topic_lookup = {
    topic.topic_id: topic
    for topic in topics
}


# Create course outcomes

co1 = CourseOutcome(
    course_id=course.course_id,
    outcome_code="CO1",
    description=(
        "Explain fundamental object-oriented "
        "programming concepts."
    ),
    outcome_number=1,
    cognitive_level="Understand"
)

co2 = CourseOutcome(
    course_id=course.course_id,
    outcome_code="CO2",
    description=(
        "Implement classes and objects "
        "using object-oriented programming."
    ),
    outcome_number=2,
    cognitive_level="Apply"
)

co3 = CourseOutcome(
    course_id=course.course_id,
    outcome_code="CO3",
    description=(
        "Analyse inheritance and "
        "polymorphism mechanisms."
    ),
    outcome_number=3,
    cognitive_level="Analyze"
)

co4 = CourseOutcome(
    course_id=course.course_id,
    outcome_code="CO4",
    description=(
        "Develop object-oriented "
        "software applications."
    ),
    outcome_number=4,
    cognitive_level="Create"
)


# Associate topics with course outcomes

co1.update_associated_topics([
    classes.topic_id,
    encapsulation.topic_id
])

co2.update_associated_topics([
    classes.topic_id,
    encapsulation.topic_id
])

co3.update_associated_topics([
    inheritance.topic_id,
    polymorphism.topic_id,
    overriding.topic_id
])

co4.update_associated_topics([
    classes.topic_id,
    encapsulation.topic_id,
    inheritance.topic_id,
    polymorphism.topic_id,
    overriding.topic_id
])


# Store course outcomes

outcomes = [
    co1,
    co2,
    co3,
    co4
]


# Display course details

print("========== UNI DIRECTOR ==========")

print("Course:", course.course_name)

print("Course Code:", course.course_code)

print("\n========== COURSE OUTCOMES ==========")


# Display course outcomes and associated topics

for outcome in sorted(
    outcomes,
    key=lambda item: item.outcome_number
):

    print("\nOutcome:", outcome.outcome_code)

    print("Description:", outcome.description)

    print("Cognitive Level:", outcome.cognitive_level)

    print("Associated Topics:")

    for topic_id in outcome.associated_topic_ids:

        topic = topic_lookup.get(topic_id)

        if topic is None:

            print(" - Unresolved topic:", topic_id)

        else:

            print(" -", topic.title)

    print("Topic Count:", outcome.get_topic_count())

    print("Verified:", outcome.is_verified)


# Reverse mapping: identify outcomes for each topic

print("\n========== TOPIC-OUTCOME MAPPING ==========")

for topic in topics:

    associated_outcomes = []

    for outcome in outcomes:

        if outcome.has_topic(topic.topic_id):

            associated_outcomes.append(
                outcome.outcome_code
            )

    print(
        topic.title,
        "->",
        ", ".join(associated_outcomes)
    )


# Calculate topic mapping coverage

mapped_topic_ids = set()

for outcome in outcomes:

    mapped_topic_ids.update(
        outcome.associated_topic_ids
    )


mapped_topics = sum(
    1 for topic in topics
    if topic.topic_id in mapped_topic_ids
)


if topics:

    mapping_coverage = (
        mapped_topics / len(topics)
    ) * 100

else:

    mapping_coverage = None


print("\n========== MAPPING SUMMARY ==========")

print("Total Course Outcomes:", len(outcomes))

print("Total Topics:", len(topics))

print("Mapped Topics:", mapped_topics)

print("Unmapped Topics:", len(topics) - mapped_topics)

if mapping_coverage is not None:

    print(
        "Topic Mapping Coverage:",
        round(mapping_coverage, 2),
        "%"
    )


# Simulate manual verification

for outcome in outcomes:

    outcome.mark_verified()


verified_outcomes = sum(
    1 for outcome in outcomes
    if outcome.is_verified
)


print("\n========== VERIFICATION ==========")

print("Verified Outcomes:", verified_outcomes)

print("Total Outcomes:", len(outcomes))


# Demonstrate correction

co3.update_description(
    "Analyse and apply inheritance and "
    "polymorphism mechanisms."
)


print("\n========== OUTCOME UPDATE ==========")

print("Outcome:", co3.outcome_code)

print("Updated Description:", co3.description)

print("Verified:", co3.is_verified)