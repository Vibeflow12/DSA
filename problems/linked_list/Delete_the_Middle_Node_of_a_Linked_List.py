import sys


class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


# Implement only this function.
# Delete the middle node and return the head of the modified list.
# The middle node is the floor(n / 2)-th node (0-indexed).


def deleteMiddle(head):
    if head == None:
        return None

    if head.next == None:
        return None

    slow = head
    fast = head
    prev = None

    while fast != None and fast.next != None:
        prev = slow
        slow = slow.next
        fast = fast.next.next

    prev.next = slow.next

    return head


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

head = deleteMiddle(head)

ans = []

cur = head

while cur:
    ans.append(str(cur.val))
    cur = cur.next

print(" ".join(ans))


# https://codeforces.com/group/DNruwPkRNA/contest/739812/problem/J
#
# Initialize:
#   - slow = head
#   - fast = head
#   - prev = None
# Move:
#   - slow one step at a time.
#   - fast two steps at a time.
#   - Before moving slow, store its current node in prev.
# But there's an important detail: the problem defines the middle using ⌊N/2⌋ (0-based indexing), which means for an even-length list, we must delete the second middle node.

# # TIME COMPLEXITY
# O(N)
#
# SAPCE COMPLEXITY
# O(1)
