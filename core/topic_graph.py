# Uni Director - Topic Graph Engine

from collections import deque

from core.academic_validator import build_lookup


# Build the prerequisite dependency graph

def build_prerequisite_graph(topics):

    lookup = build_lookup(topics, "topic_id")

    graph = {}

    for topic_id, topic in lookup.items():

        dependencies = []
        seen = set()

        for prerequisite_id in topic.prerequisite_topic_ids:

            if prerequisite_id == topic_id:
                raise ValueError(
                    "A topic cannot depend on itself."
                )

            if prerequisite_id not in lookup:
                raise ValueError(
                    f"Missing prerequisite: {prerequisite_id}"
                )

            if prerequisite_id in seen:
                raise ValueError(
                    "Duplicate prerequisite reference."
                )

            seen.add(prerequisite_id)
            dependencies.append(prerequisite_id)

        graph[topic_id] = dependencies

    return graph


# Build the parent-child hierarchy graph

def build_hierarchy_graph(topics):

    lookup = build_lookup(topics, "topic_id")

    graph = {}

    for topic_id, topic in lookup.items():

        graph[topic_id] = []

        parent_id = topic.parent_topic_id

        if parent_id is None:
            continue

        if parent_id == topic_id:
            raise ValueError(
                "A topic cannot be its own parent."
            )

        if parent_id not in lookup:
            raise ValueError(
                "Parent topic does not exist."
            )

        parent = lookup[parent_id]

        if parent.unit_id != topic.unit_id:
            raise ValueError(
                "Parent and child must belong to the same unit."
            )

        graph[topic_id].append(parent_id)

    return graph


# Detect cycles using Depth-First Search

def detect_cycle(graph):

    visited = set()
    active = set()
    path = []

    def dfs(node):

        if node in active:

            start = path.index(node)

            return path[start:] + [node]

        if node in visited:
            return None

        visited.add(node)
        active.add(node)
        path.append(node)

        for neighbour in graph[node]:

            if neighbour not in graph:
                raise ValueError(
                    f"Unknown graph node: {neighbour}"
                )

            cycle = dfs(neighbour)

            if cycle is not None:
                return cycle

        path.pop()
        active.remove(node)

        return None

    for node in graph:

        cycle = dfs(node)

        if cycle is not None:
            return cycle

    return None


# Generate a prerequisite-based learning order

def topological_sort(graph):

    # Number of prerequisites for each topic

    indegree = {
        node: 0 for node in graph
    }

    # Reverse relationships:
    # prerequisite -> dependent topics

    dependents = {
        node: [] for node in graph
    }

    for topic_id, prerequisites in graph.items():

        for prerequisite_id in prerequisites:

            if prerequisite_id not in graph:
                raise ValueError(
                    "Unknown prerequisite node."
                )

            indegree[topic_id] += 1

            dependents[prerequisite_id].append(
                topic_id
            )

    # Start with topics having no prerequisites

    queue = deque(
        node for node in graph
        if indegree[node] == 0
    )

    learning_order = []

    while queue:

        current = queue.popleft()

        learning_order.append(current)

        for dependent in dependents[current]:

            indegree[dependent] -= 1

            if indegree[dependent] == 0:
                queue.append(dependent)

    # Not all topics processed means a cycle exists

    if len(learning_order) != len(graph):
        raise ValueError(
            "Circular dependency prevents learning order."
        )

    return learning_order


# Retrieve all direct and indirect prerequisites

def get_all_prerequisites(topic_id, graph):

    if topic_id not in graph:
        raise ValueError(
            "Requested topic does not exist."
        )

    # Validate graph and obtain a safe learning order

    learning_order = topological_sort(graph)

    prerequisites = set()

    stack = list(graph[topic_id])

    while stack:

        current = stack.pop()

        if current in prerequisites:
            continue

        prerequisites.add(current)

        stack.extend(graph[current])

    # Return prerequisites in learning order

    return [
        node for node in learning_order
        if node in prerequisites
    ]


# Identify topics whose prerequisites are completed

def get_available_topics(graph, completed_topic_ids):

    completed = set(completed_topic_ids)

    for topic_id in completed:

        if topic_id not in graph:
            raise ValueError(
                "Completed topic does not exist."
            )

    learning_order = topological_sort(graph)

    available = []

    for topic_id in learning_order:

        if topic_id in completed:
            continue

        if all(
            prerequisite in completed
            for prerequisite in graph[topic_id]
        ):

            available.append(topic_id)

    return available


# Convert topic IDs into readable topic names

def get_topic_titles(topic_ids, topics):

    lookup = build_lookup(topics, "topic_id")

    return [
        lookup[topic_id].title
        for topic_id in topic_ids
    ]


# Validate the complete topic graph

def validate_topic_graph(topics):

    topics = list(topics)

    lookup = build_lookup(topics, "topic_id")

    hierarchy_graph = build_hierarchy_graph(topics)

    prerequisite_graph = build_prerequisite_graph(topics)

    # Check circular hierarchy relationships

    hierarchy_cycle = detect_cycle(hierarchy_graph)

    if hierarchy_cycle is not None:

        titles = [
            lookup[node].title
            for node in hierarchy_cycle
        ]

        raise ValueError(
            "Circular topic hierarchy: "
            + " -> ".join(titles)
        )

    # Check circular prerequisite relationships

    prerequisite_cycle = detect_cycle(
        prerequisite_graph
    )

    if prerequisite_cycle is not None:

        titles = [
            lookup[node].title
            for node in prerequisite_cycle
        ]

        raise ValueError(
            "Circular prerequisite dependency: "
            + " -> ".join(titles)
        )

    learning_order = topological_sort(
        prerequisite_graph
    )

    return {
        "is_valid": True,

        "total_topics": len(lookup),

        "total_prerequisite_relationships": sum(
            len(dependencies)
            for dependencies in prerequisite_graph.values()
        ),

        "total_hierarchy_relationships": sum(
            len(parents)
            for parents in hierarchy_graph.values()
        ),

        "independent_topics": [
            topic_id
            for topic_id, dependencies
            in prerequisite_graph.items()
            if not dependencies
        ],

        "learning_order": learning_order,

        "learning_order_titles": [
            lookup[topic_id].title
            for topic_id in learning_order
        ]
    }