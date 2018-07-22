import unittest

from solution import Queue


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        q = Queue()
        q.push(1)
        q.push(2)
        self.assertEqual(q.pop(), 1)
        q.push(3)
        self.assertEqual([q.peek(), q.pop(), q.pop()], [2, 2, 3])

    def test_case_2(self):
        with self.assertRaises(IndexError):
            Queue().pop()


if __name__ == "__main__":
    unittest.main()
