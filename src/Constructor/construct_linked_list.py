
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, value): # create new node
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

  #  def append(self, value): # create new node - add node to the end

  #  def prepend(self, value): # create new node - add node to beginning

  #  def insert(self, index, value): # create new node - insert node

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
my_linked_list = LinkedList(numbers)
print(my_linked_list.head.value)
print(my_linked_list.tail.value)
