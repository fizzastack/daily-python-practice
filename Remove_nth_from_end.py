class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def remove_nth(head, n):
    dummy = Node(0)
    dummy.next = head

    slow = fast = dummy

    for i in range(n):
        fast = fast.next

    while fast.next:
        slow = slow.next
        fast = fast.next

    slow.next = slow.next.next

    return dummy.next


head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)

result = remove_nth(head, 2)

while result:
    print(result.data, end=" ")
    result = result.next
