class Stack:
    def __init__(self):
        self._items = []          

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

if __name__ == "__main__":
        s = Stack()
        s.push(("html", 1))
        s.push(("body", 2))
        print(s.peek())     
        print(s.pop())       
        print(s.pop())     
        print(s.is_empty())  