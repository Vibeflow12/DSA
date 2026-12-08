import sys


class Node:
    def __init__(self, v):
        self.val = v
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def build(self, n, elements):
        self.head = None
        tail = None
        for i in range(n):
            node = Node(elements[i])
            if not self.head:
                self.head = tail = node
            else:
                tail.next = node
                tail = node


"""
    Implement the function below.
    It should print the linked list in the required format.
"""


def printList(head):
    # Your code here
    temp = head

    while temp != None:
        print(temp.val, end=" ")
        print("->", end=" ")
        temp = temp.next
    print("X")


def main():
    # Fast I/O for Codeforces
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    n = int(input_data[0])

    # Parse the next 'n' elements for the linked list
    elements = [int(x) for x in input_data[1 : n + 1]]

    ll = LinkedList()
    ll.build(n, elements)

    printList(ll.head)


if __name__ == "__main__":
    main()


# https://codeforces.com/group/DNruwPkRNA/contest/739812/my
# TIME COMPLEXITY
# O(N)
#
# SAPCE COMPLEXITY
# O(1)
