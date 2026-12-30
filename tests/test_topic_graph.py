# Uni Director - Topic Graph Tests

import unittest

from models.topic import Topic

from core.topic_graph import (
    build_prerequisite_graph,
    build_hierarchy_graph,
    detect_cycle,
    topological_sort,
    get_all_prerequisites,
    get_available_topics,
    get_topic_titles,
    validate_topic_graph
)


class TestTopicGraph(unittest.TestCase):

    def setUp(self):

        self.a = Topic("unit-1", "Variables", 1)

        self.b = Topic(
            "unit-1",
            "Loops",
            2,
            prerequisite_topic_ids=[
                self.a.topic_id
            ]
        )

        self.c = Topic(
            "unit-1",
            "Functions",
            3,
            prerequisite_topic_ids=[
                self.b.topic_id
            ]
        )

        self.topics = [
            self.a,
            self.b,
            self.c
        ]

    def graph(self):

        return build_prerequisite_graph(
            self.topics
        )

    def test_valid_graph(self):

        result = validate_topic_graph(self.topics)

        self.assertTrue(result["is_valid"])

    def test_topic_count(self):

        result = validate_topic_graph(self.topics)

        self.assertEqual(result["total_topics"], 3)

    def test_relationship_count(self):

        result = validate_topic_graph(self.topics)

        self.assertEqual(
            result["total_prerequisite_relationships"],
            2
        )

    def test_graph_construction(self):

        self.assertEqual(
            self.graph()[self.b.topic_id],
            [self.a.topic_id]
        )

    def test_independent_topic(self):

        result = validate_topic_graph(self.topics)

        self.assertEqual(
            result["independent_topics"],
            [self.a.topic_id]
        )

    def test_valid_learning_order(self):

        result = topological_sort(self.graph())

        self.assertEqual(
            result,
            [
                self.a.topic_id,
                self.b.topic_id,
                self.c.topic_id
            ]
        )

    def test_learning_order_titles(self):

        result = validate_topic_graph(self.topics)

        self.assertEqual(
            result["learning_order_titles"],
            ["Variables", "Loops", "Functions"]
        )

    def test_no_cycle(self):

        self.assertIsNone(
            detect_cycle(self.graph())
        )

    def test_two_topic_cycle(self):

        self.a.add_prerequisite(
            self.b.topic_id
        )

        with self.assertRaises(ValueError):

            validate_topic_graph(self.topics)

    def test_three_topic_cycle(self):

        self.a.add_prerequisite(
            self.c.topic_id
        )

        with self.assertRaises(ValueError):

            validate_topic_graph(self.topics)

    def test_cycle_path(self):

        cycle = detect_cycle({
            "A": ["B"],
            "B": ["C"],
            "C": ["A"]
        })

        self.assertEqual(
            cycle,
            ["A", "B", "C", "A"]
        )

    def test_topological_sort_rejects_cycle(self):

        with self.assertRaises(ValueError):

            topological_sort({
                "A": ["B"],
                "B": ["A"]
            })

    def test_missing_prerequisite(self):

        self.b.add_prerequisite("missing-id")

        with self.assertRaises(ValueError):

            self.graph()

    def test_self_prerequisite(self):

        self.a.prerequisite_topic_ids = [
            self.a.topic_id
        ]

        with self.assertRaises(ValueError):

            self.graph()

    def test_duplicate_prerequisite(self):

        self.b.prerequisite_topic_ids = [
            self.a.topic_id,
            self.a.topic_id
        ]

        with self.assertRaises(ValueError):

            self.graph()

    def test_duplicate_topic_id(self):

        self.topics.append(self.a)

        with self.assertRaises(ValueError):

            self.graph()

    def test_all_prerequisites(self):

        result = get_all_prerequisites(
            self.c.topic_id,
            self.graph()
        )

        self.assertEqual(
            result,
            [self.a.topic_id, self.b.topic_id]
        )

    def test_no_prerequisites(self):

        result = get_all_prerequisites(
            self.a.topic_id,
            self.graph()
        )

        self.assertEqual(result, [])

    def test_missing_requested_topic(self):

        with self.assertRaises(ValueError):

            get_all_prerequisites(
                "missing-id",
                self.graph()
            )

    def test_initial_available_topics(self):

        result = get_available_topics(
            self.graph(),
            []
        )

        self.assertEqual(
            result,
            [self.a.topic_id]
        )

    def test_available_after_completion(self):

        result = get_available_topics(
            self.graph(),
            [self.a.topic_id]
        )

        self.assertEqual(
            result,
            [self.b.topic_id]
        )

    def test_all_topics_completed(self):

        result = get_available_topics(
            self.graph(),
            [
                self.a.topic_id,
                self.b.topic_id,
                self.c.topic_id
            ]
        )

        self.assertEqual(result, [])

    def test_unknown_completed_topic(self):

        with self.assertRaises(ValueError):

            get_available_topics(
                self.graph(),
                ["missing-id"]
            )

    def test_valid_hierarchy(self):

        self.b.update_parent_topic(
            self.a.topic_id
        )

        graph = build_hierarchy_graph(
            self.topics
        )

        self.assertEqual(
            graph[self.b.topic_id],
            [self.a.topic_id]
        )

    def test_missing_parent(self):

        self.b.update_parent_topic(
            "missing-id"
        )

        with self.assertRaises(ValueError):

            build_hierarchy_graph(self.topics)

    def test_self_parent(self):

        self.a.parent_topic_id = self.a.topic_id

        with self.assertRaises(ValueError):

            build_hierarchy_graph(self.topics)

    def test_circular_hierarchy(self):

        self.a.update_parent_topic(
            self.b.topic_id
        )

        self.b.update_parent_topic(
            self.a.topic_id
        )

        with self.assertRaises(ValueError):

            validate_topic_graph(self.topics)

    def test_cross_unit_parent(self):

        self.b.unit_id = "unit-2"

        self.b.update_parent_topic(
            self.a.topic_id
        )

        with self.assertRaises(ValueError):

            build_hierarchy_graph(self.topics)

    def test_topic_titles(self):

        result = get_topic_titles(
            [self.a.topic_id, self.c.topic_id],
            self.topics
        )

        self.assertEqual(
            result,
            ["Variables", "Functions"]
        )

    def test_empty_graph(self):

        result = validate_topic_graph([])

        self.assertTrue(result["is_valid"])

        self.assertEqual(
            result["learning_order"],
            []
        )

    def test_disconnected_graph(self):

        graph = {
            "A": [],
            "B": ["A"],
            "C": [],
            "D": ["C"]
        }

        order = topological_sort(graph)

        self.assertEqual(len(order), 4)

        self.assertLess(
            order.index("A"),
            order.index("B")
        )

        self.assertLess(
            order.index("C"),
            order.index("D")
        )

    def test_shared_prerequisite(self):

        graph = {
            "A": [],
            "B": ["A"],
            "C": ["A"],
            "D": ["B", "C"]
        }

        self.assertIsNone(detect_cycle(graph))

        result = get_all_prerequisites(
            "D",
            graph
        )

        self.assertEqual(
            set(result),
            {"A", "B", "C"}
        )

    def test_unknown_graph_node(self):

        with self.assertRaises(ValueError):

            topological_sort({
                "A": ["missing"]
            })

    def test_cycle_in_disconnected_component(self):

        graph = {
            "A": [],
            "B": ["C"],
            "C": ["B"]
        }

        self.assertIsNotNone(
            detect_cycle(graph)
        )

    def test_multiple_prerequisites_required(self):

        graph = {
            "A": [],
            "B": [],
            "C": ["A", "B"]
        }

        result = get_available_topics(
            graph,
            ["A"]
        )

        self.assertEqual(result, ["B"])


if __name__ == "__main__":

    unittest.main()