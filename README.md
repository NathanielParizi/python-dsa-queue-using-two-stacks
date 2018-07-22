# Queue using two stacks in Python

Use two stacks to move each element from input to output at most once.

## Worked test case

```python
import unittest
from solution import Queue

class Example(unittest.TestCase):
    def test_example(self):
        q = Queue()
        q.push(1)
        q.push(2)
        self.assertEqual(q.pop(), 1)
        q.push(3)
        self.assertEqual([q.peek(), q.pop(), q.pop()], [2, 2, 3])
```

## Big O complexity

Amortized O(1) per operation. A single transfer takes O(n) time. O(n) space.

## Run the tests

```sh
python3 -m unittest -v
```
