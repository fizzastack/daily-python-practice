
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def reverse_list(head):

    previous = None
    current = head

    while current:

        next_node = current.next

        current.next = previous

        previous = current
        current = next_node

    return previous


def print_list(head):

    while head:
        print(head.data, end=" -> ")
        head = head.next

    print("None")


# Create linked list
head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)

print("Original list:")
print_list(head)

head = reverse_list(head)

print("Reversed list:")
print_list(head)
