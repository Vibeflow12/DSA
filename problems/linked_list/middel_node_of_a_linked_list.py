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


def findMiddle(head):
    # Your code here

    if head == None:
        return None

    slow = head
    fast = head

    while fast.next != None and fast.next.next != None:
        slow = slow.next
        fast = fast.next.next

    return slow


def main():
    # Fast I/O
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    n = int(input_data[0])
    elements = [int(val) for val in input_data[1 : n + 1]]

    ll = LinkedList()
    ll.build(n, elements)

    mid = findMiddle(ll.head)
    if mid:
        print(mid.val)


if __name__ == "__main__":
    main()

# https://codeforces.com/group/DNruwPkRNA/contest/739812/problem/G
#
# use two pointer techinque
#
# Initialize:
#   - slow = head
#   - fast = head
# Move:
#   - slow by one node.
#   - fast by two nodes.
#
# # TIME COMPLEXITY
# O(N)
#
# SAPCE COMPLEXITY
# O(1)
