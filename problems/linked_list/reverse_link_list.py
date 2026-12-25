import sys


class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


# Implement only this function.
# Reverse the singly linked list and return the head of the reversed list.


def reverseList(head):
    prev = None
    curr = head

    while curr != None:
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node

    return prev


data = sys.stdin.read().split()

ptr = 0

n = int(data[ptr])
ptr += 1

head = None
tail = None

for _ in range(n):
    node = Node(int(data[ptr]))
    ptr += 1

    if head is None:
        head = tail = node
    else:
        tail.next = node
        tail = node

head = reverseList(head)

ans = []

cur = head

while cur:
    ans.append(str(cur.val))
    cur = cur.next

print(" ".join(ans))

# https://codeforces.com/group/DNruwPkRNA/contest/739812/problem/L

# TIME COMPLEXITY
# O(N)
#
# SPACE COMPLEXITY
# O(1)
