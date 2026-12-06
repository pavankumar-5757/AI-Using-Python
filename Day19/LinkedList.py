class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def insertAtBeginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    def insertAtEnd(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        temp.next = new_node
    def delete(self, data):
        if self.head is None:
            print("Linked List is empty")
            return
        if self.head.data == data:
            self.head = self.head.next
            return
        temp = self.head
        while temp.next is not None:
            if temp.next.data == data:
                temp.next = temp.next.next
                return
            temp = temp.next
        print("Element not found")
    def search(self, data):
        temp = self.head
        while temp is not None:
            if temp.data == data:
                return True
            temp = temp.next
        return False
    def display(self):
        if self.head is None:
            print("Linke List is empty")
            return
        print("Linked List elements: ", end = " ")
        temp = self.head
        while temp is not None:
            print(temp.data, end = " ")
            temp = temp.next
        print("None")

ll = LinkedList()
ll.insertAtEnd(10)
ll.insertAtEnd(20)
ll.insertAtEnd(30)
print("Linked List: ", ll.display())
ll.insertAtBeginning(5)
ll.display()
print("Is 20 present?: ", ll.search(20))
ll.delete(20)
ll.display()