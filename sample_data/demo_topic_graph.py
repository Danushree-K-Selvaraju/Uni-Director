# Uni Director - Topic Graph Demonstration

from models.topic import Topic

from core.topic_graph import (
    build_prerequisite_graph,
    validate_topic_graph,
    get_all_prerequisites,
    get_available_topics,
    get_topic_titles
)


# Create sample learning topics

variables = Topic(
    unit_id="sample-unit-id",
    title="Variables",
    topic_number=1
)

conditions = Topic(
    unit_id="sample-unit-id",
    title="Conditions",
    topic_number=2,
    prerequisite_topic_ids=[
        variables.topic_id
    ]
)

loops = Topic(
    unit_id="sample-unit-id",
    title="Loops",
    topic_number=3,
    prerequisite_topic_ids=[
        variables.topic_id
    ]
)

functions = Topic(
    unit_id="sample-unit-id",
    title="Functions",
    topic_number=4,
    prerequisite_topic_ids=[
        conditions.topic_id,
        loops.topic_id
    ]
)

recursion = Topic(
    unit_id="sample-unit-id",
    title="Recursion",
    topic_number=5,
    prerequisite_topic_ids=[
        functions.topic_id
    ]
)


topics = [
    variables,
    conditions,
    loops,
    functions,
    recursion
]


print("========== UNI DIRECTOR ==========")


# Validate the topic graph

print("\n----- Graph Validation -----")

result = validate_topic_graph(topics)

print("Graph Valid:", result["is_valid"])

print("Total Topics:", result["total_topics"])

print(
    "Prerequisite Relationships:",
    result["total_prerequisite_relationships"]
)


# Display learning order

print("\n----- Recommended Learning Order -----")

for number, title in enumerate(
    result["learning_order_titles"],
    start=1
):

    print(number, "-", title)


# Build prerequisite graph

graph = build_prerequisite_graph(topics)


# Retrieve prerequisites for recursion

print("\n----- Prerequisites for Recursion -----")

required = get_all_prerequisites(
    recursion.topic_id,
    graph
)

for title in get_topic_titles(required, topics):

    print("-", title)


# Simulate student learning progress

print("\n----- Available Topics -----")

completed = [
    variables.topic_id
]

available = get_available_topics(
    graph,
    completed
)

for title in get_topic_titles(available, topics):

    print("-", title)


# Introduce a circular dependency

print("\n----- Circular Dependency Test -----")

variables.add_prerequisite(
    recursion.topic_id
)

try:

    validate_topic_graph(topics)

except ValueError as error:

    print("Validation Error:", error)

finally:

    variables.remove_prerequisite(
        recursion.topic_id
    )


# Final validation

print("\n----- Final Validation -----")

print(
    "Graph Valid:",
    validate_topic_graph(topics)["is_valid"]
)