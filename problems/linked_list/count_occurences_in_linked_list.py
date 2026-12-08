import sys


class Node:
    def __init__(self, v):
        self.val = v
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def build(self, n, elements):
        tail = None
        for i in range(n):
            node = Node(elements[i])
            if not self.head:
                self.head = tail = node
            else:
                tail.next = node
                tail = node


"""
    Implement only the function below.
"""


def countX(head, x):
    # Your code here
    temp = head

    count = 0

    while temp != None:
        if temp.val == x:
            count += 1
        temp = temp.next

    return count


def main():
    # Fast I/O
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    n = int(input_data[0])

    # Extract the n elements for the linked list
    elements = [int(val) for val in input_data[1 : n + 1]]

    ll = LinkedList()
    ll.build(n, elements)

    # Extract the target value x
    x = int(input_data[n + 1])

    print(countX(ll.head, x))


if __name__ == "__main__":
    main()


# https://codeforces.com/group/DNruwPkRNA/contest/739812/problem/C
# # TIME COMPLEXITY
# O(N)
#
# SAPCE COMPLEXITY
# O(1)
