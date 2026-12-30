# Uni Director - Topic Model Demonstration

from models.course import Course
from models.syllabus_unit import SyllabusUnit
from models.topic import Topic


# Create a sample course

course = Course(
    semester_id="sample-semester-id",
    course_name="Object Oriented Programming",
    course_code="CSE101",
    credits=4
)


# Create a syllabus unit

unit = SyllabusUnit(
    course_id=course.course_id,
    unit_number=3,
    title="Inheritance",
    teaching_hours=8
)


# Create main topics

introduction = Topic(
    unit_id=unit.unit_id,
    title="Introduction to Inheritance",
    topic_number=1,
    description="Fundamental principles of inheritance.",
    keywords=[
        "Parent Class",
        "Child Class",
        "Code Reusability"
    ]
)


types = Topic(
    unit_id=unit.unit_id,
    title="Types of Inheritance",
    topic_number=2,
    keywords=[
        "Inheritance",
        "Class Hierarchy"
    ]
)


overriding = Topic(
    unit_id=unit.unit_id,
    title="Method Overriding",
    topic_number=3,
    keywords=[
        "Polymorphism",
        "Runtime Binding"
    ]
)


# Create subtopics

single = Topic(
    unit_id=unit.unit_id,
    title="Single Inheritance",
    topic_number=1,
    parent_topic_id=types.topic_id
)


multilevel = Topic(
    unit_id=unit.unit_id,
    title="Multilevel Inheritance",
    topic_number=2,
    parent_topic_id=types.topic_id
)


hierarchical = Topic(
    unit_id=unit.unit_id,
    title="Hierarchical Inheritance",
    topic_number=3,
    parent_topic_id=types.topic_id
)


# Define sample prerequisite relationships

types.add_prerequisite(
    introduction.topic_id
)

single.add_prerequisite(
    introduction.topic_id
)

multilevel.add_prerequisite(
    single.topic_id
)

hierarchical.add_prerequisite(
    single.topic_id
)

overriding.add_prerequisite(
    introduction.topic_id
)


# Store all topics

topics = [
    introduction,
    types,
    overriding,
    single,
    multilevel,
    hierarchical
]


# Create a topic lookup dictionary

topic_lookup = {
    topic.topic_id: topic
    for topic in topics
}


# Recursive function to display topic hierarchy

def display_topics(parent_id=None, level=0):

    children = [
        topic for topic in topics
        if topic.parent_topic_id == parent_id
    ]

    children.sort(
        key=lambda topic: topic.topic_number
    )

    for topic in children:

        indentation = "    " * level

        print(
            f"{indentation}{topic.topic_number}. "
            f"{topic.title}"
        )

        display_topics(
            topic.topic_id,
            level + 1
        )


# Display syllabus structure

print("========== UNI DIRECTOR ==========")

print("Course:", course.course_name)

print("Unit:", unit.title)

print("\n========== TOPIC HIERARCHY ==========")

display_topics()


# Display prerequisites

print("\n========== PREREQUISITES ==========")

for topic in topics:

    if topic.prerequisite_topic_ids:

        print("\nTopic:", topic.title)

        for prerequisite_id in topic.prerequisite_topic_ids:

            prerequisite = topic_lookup.get(
                prerequisite_id
            )

            if prerequisite is not None:

                print(
                    "Learn first:",
                    prerequisite.title
                )


# Display keywords

print("\n========== KEYWORDS ==========")

for topic in topics:

    if topic.keywords:

        print(
            topic.title,
            ":",
            ", ".join(topic.keywords)
        )


# Count main topics and subtopics

main_topics = sum(
    1 for topic in topics
    if not topic.is_subtopic()
)

subtopics = sum(
    1 for topic in topics
    if topic.is_subtopic()
)


print("\n========== SYLLABUS SUMMARY ==========")

print("Main Topics:", main_topics)

print("Subtopics:", subtopics)

print("Total Topic Records:", len(topics))


# Simulate manual verification

for topic in topics:

    topic.mark_verified()


verified_topics = sum(
    1 for topic in topics
    if topic.is_verified
)

print("Verified Topics:", verified_topics)


# Demonstrate correction

introduction.add_keyword("Extends Keyword")

print("\n========== TOPIC UPDATE ==========")

print("Topic:", introduction.title)

print("Updated Keywords:", introduction.keywords)

print("Verified:", introduction.is_verified)