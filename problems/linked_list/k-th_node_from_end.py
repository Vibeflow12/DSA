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


def kthFromEnd(head, k):
    # Your code here
    if head == None:
        return None

    slow = head
    fast = head

    for i in range(k):
        fast = fast.next

    while fast != None:
        slow = slow.next
        fast = fast.next

    return slow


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

    ans = kthFromEnd(ll.head, k)
    if ans:
        print(ans.val)


if __name__ == "__main__":
    main()

# https://codeforces.com/group/DNruwPkRNA/contest/739812/problem/F
#
# use two pointer techinque
# 1. Initialize both slow and fast at head.
# 2. Move fast forward by k nodes.
# 3. Now move both pointers one node at a time.
# 4. When fast reaches None, slow will point to the Kth node from the end.
#
# # TIME COMPLEXITY
# O(N)
#
# SAPCE COMPLEXITY
# O(1)
