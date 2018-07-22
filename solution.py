class Queue:
    """Use two stacks to move each element from input to output at most once."""
    def __init__(self):
        self.incoming = []
        self.outgoing = []

    def push(self, value):
        self.incoming.append(value)

    def peek(self):
        if not self.outgoing:
            while self.incoming:
                self.outgoing.append(self.incoming.pop())
        return self.outgoing[-1]

    def pop(self):
        self.peek()
        return self.outgoing.pop()
