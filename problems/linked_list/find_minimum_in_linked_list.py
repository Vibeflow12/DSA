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


def findMin(head):
    # Your code here
    if head is None:
        return head

    min_val = head.val
    temp = head.next

    while temp != None:
        min_val = min(min_val, temp.val)
        temp = temp.next
    return min_val


def main():
    # Fast I/O
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    n = int(input_data[0])
    elements = [int(x) for x in input_data[1 : n + 1]]

    ll = LinkedList()
    ll.build(n, elements)

    print(findMin(ll.head))


if __name__ == "__main__":
    main()

# https://codeforces.com/group/DNruwPkRNA/contest/739812/problem/D
# # TIME COMPLEXITY
# O(N)
#
# SAPCE COMPLEXITY
# O(1)
