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


def findKth(head, k):
    # Your code here
    if head == None:
        return -1

    temp = head
    count = 1

    while temp != None:
        if count == k:
            return temp.val

        count += 1
        temp = temp.next
    return -1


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

    # Extract the target value k
    k = int(input_data[n + 1])

    print(findKth(ll.head, k))


if __name__ == "__main__":
    main()


# https://codeforces.com/group/DNruwPkRNA/contest/739812/problem/E
# # TIME COMPLEXITY
# O(N)
#
# SAPCE COMPLEXITY
# O(1)
