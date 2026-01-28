class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        """
        Adds item to the top of the stack
        """
        return self.stack.append(item)

    def pop(self):
        """
        Removes and return the item from the top of the stack
        """
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.stack.pop()

    def peek(self):
        """
        Returns the item at the top of the stack without removing it
        """
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.stack[-1]

    def is_empty(self):
        """
        Checks if stack is empty
        """
        return len(self.stack) == 0

    def size(self):
        """
        Returns the number of items in the queue
        """
        return len(self.stack)


if __name__ == "__main__":
    s = Stack()

    s.push("A")
    s.push("B")
    print("Top:", s.peek())
    print("Pop:", s.pop())
    print("Pop:", s.pop())
    print("Empty?", s.is_empty())
