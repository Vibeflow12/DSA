class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


# Implement only this function.


def deleteNode(node):
    node.val = node.next.val
    node.next = node.next.next

    pass


n = int(input())

arr = list(map(int, input().split()))

head = None
tail = None

for x in arr:
    node = Node(x)

    if head is None:
        head = tail = node
    else:
        tail.next = node
        tail = node

pos = int(input())

cur = head

for _ in range(pos):
    cur = cur.next

deleteNode(cur)

cur = head

ans = []

while cur:
    ans.append(str(cur.val))
    cur = cur.next

print(" ".join(ans))

# https://codeforces.com/group/DNruwPkRNA/contest/739812/problem/I
#
# use two pointer techinque
#
#  Copy the value of the next node into the current node.
#  Change the current node's next to skip the next node.(curr.next.next)

# # TIME COMPLEXITY
# O(1)
#
# SAPCE COMPLEXITY
# O(1)
