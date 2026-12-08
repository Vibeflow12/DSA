import sys


class Node:
    def __init__(self, v):
        self.val = v
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def build(self, n, iterator):
        tail = None
        for _ in range(n):
            node = Node(int(next(iterator)))
            if not self.head:
                self.head = tail = node
            else:
                tail.next = node
                tail = node

    def getTail(self):
        cur = self.head
        if not cur:
            return None
        while cur.next:
            cur = cur.next
        return cur


"""
    Implement only the function below.
"""


def getIntersectionNode(headA, headB):
    # Your code here
    p1 = headA
    p2 = headB

    while p1 != p2:
        if p1 == None:
            p1 = headB
        else:
            p1 = p1.next

        if p2 == None:
            p2 = headA
        else:
            p2 = p2.next

    return p1


def main():
    # Fast I/O
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    iterator = iter(input_data)

    nA = int(next(iterator))
    nB = int(next(iterator))
    common = int(next(iterator))

    A = LinkedList()
    B = LinkedList()
    C = LinkedList()

    A.build(nA - common, iterator)
    B.build(nB - common, iterator)
    C.build(common, iterator)

    common_head = C.head

    if A.getTail():
        A.getTail().next = common_head
    else:
        A.head = common_head

    if B.getTail():
        B.getTail().next = common_head
    else:
        B.head = common_head

    ans = getIntersectionNode(A.head, B.head)
    if not ans:
        print(-1)
    else:
        print(ans.val)


if __name__ == "__main__":
    main()


# https://codeforces.com/group/DNruwPkRNA/contest/739812/problem/H
#
# use two pointer techinque
#
# Move both pointers one node at a time.
#   - When p1 reaches the end of list A (NULL), redirect it to headB.
#   - When p2 reaches the end of list B (NULL), redirect it to headA.
#   - Continue until p1 == p2.
# At that point:
#   - If they meet at a node, that's the intersection.
#   - If they both become NULL, there is no intersection.

# # TIME COMPLEXITY
# O(N + M)
#
# SAPCE COMPLEXITY
# O(1)
