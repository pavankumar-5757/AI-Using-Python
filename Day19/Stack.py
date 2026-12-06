class Stack:
    def __init__(self, size):
        self.stack = [0] * size
        self.top = -1
        self.size = size
    
    def push(self, val):
        if self.top == self.size - 1:
            print("Stack Overflow")
        else:
            self.top = self.top + 1
            self.stack[self.top] = val
    
    def pop(self):
        if self.top == -1:
            print("Stack Underflow")
        else:
            val = self.stack[self.top]
            self.top = self.top - 1
            return val
    
    def peek(self):
        if self.top == -1:
            print("Stack is empty")
        else:
            return self.stack[self.top]
    
    def display(self):
        if self.top == -1:
            print("Stack is empty")
        else:
            print("Stack elements: ", end = " ")
            i = self.top
            while i >= 0:
                print(self.stack[i], end = " ")
                i -= 1
        print()

s = Stack(5)
s.display()
s.push(10)
s.push(20)
s.push(30)
s.display()
print("Top element: ", s.peek())
print("Popped: ", s.pop())
s.display()