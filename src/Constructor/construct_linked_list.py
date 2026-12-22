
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

    def print_list(self):
        values = []
        temp = self.head

        while temp is not None:
            values.append(str(temp.value))
            temp = temp.next

            print(" -> ".join(values) if values else "empty list")

    # def print_list(self):
    #     # Prints every value, from head to the end of the list.
    #
    #     # Start at the first node.
    #     temp = self.head
    #     print(temp.value)
    #
    #     # Keep going until temp moves past the last node to None.
    #     while temp is not None:
    #         print(temp.value)
    #
    #         # Move to the next node.
    #         temp = temp.next

    def append(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
        return True

    def remove(self, value):
        if self.length == 0:
            return None

        if self.head.value == value:
            self.head = self.head.next
            self.length -= 1
            return True

    def pop(self):
        if self.length == 0:
            return None
        temp = self.head
        pre = self.head
        while(temp.next):
            pre = temp
            temp = temp.next
        self.tail = pre
        self.tail.next = None
        self.length -= 1
        if self.length == 0:
            self.head = None
            self.tail = None
        return temp


#  def prepend(self, value): # create new node - add node to beginning

#  def insert(self, index, value): # create new node - insert node

my_linked_list = LinkedList(11)
my_linked_list.append(3)
my_linked_list.append(23)
my_linked_list.append(7)

# my_linked_list.print_list()

print('Popped:', my_linked_list.pop().value)
print('Tail:', my_linked_list.tail.value)
print('Length:', my_linked_list.length)
my_linked_list.print_list()

my_linked_list.pop()
print('Popped:', my_linked_list.pop().value)
print('Head:', my_linked_list.head)
print('Tail:', my_linked_list.tail)
print('Pop on empty list:', my_linked_list.pop())
my_linked_list.print_list()


