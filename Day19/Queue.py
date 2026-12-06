class Queue:
    def __init__(self, size):
        self.queue = [0] * size
        self.size = size
        self.front = 0
        self.rear = -1
    
    def enqueue(self, val):
        if self.rear == self.size - 1:
            print("Queue Overflow")
        else:
            self.rear = self.rear + 1
            self.queue[self.rear] = val
    
    def dequeue(self):
        if self.front > self.rear:
            print("Queue Overflow")
        else:
            val = self.queue[self.front]
            self.front = self.front + 1
            return val
    
    def peek(self):
        if self.front > self.rear:
            print("Queue is empty")
        else:
            return self.queue[self.front]

    def display(self):
        if self.front > self.rear:
            print("Queue is empty")
        else:
            print("Queue Elements:", end = " ")
            i = self.front
            while i <= self.rear:
                print(self.queue[i], end = " ")
                i += 1
            print()

q = Queue(5)
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()
print("Front element: ", q.peek())
print("Deleted: ", q.dequeue())
q.display()