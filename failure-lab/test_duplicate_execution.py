import unittest


class SimulatedProcessor:
    def __init__(self):
        self.effects = []
        self.completed = {}

    def unsafe(self, key):
        self.effects.append(key)

    def guarded(self, key):
        if key not in self.completed:
            self.effects.append(key)
            self.completed[key] = "completed"
        return self.completed[key]


class DuplicateExecutionTests(unittest.TestCase):
    def test_unsafe_retry_duplicates_effect(self):
        processor = SimulatedProcessor()
        processor.unsafe("request-1")
        processor.unsafe("request-1")
        self.assertEqual(len(processor.effects), 2)

    def test_sequential_retry_reuses_result(self):
        processor = SimulatedProcessor()
        self.assertEqual(processor.guarded("request-1"), "completed")
        self.assertEqual(processor.guarded("request-1"), "completed")
        self.assertEqual(len(processor.effects), 1)

    def test_distinct_requests_are_not_suppressed(self):
        processor = SimulatedProcessor()
        processor.guarded("request-1")
        processor.guarded("request-2")
        self.assertEqual(len(processor.effects), 2)


if __name__ == "__main__":
    unittest.main()
