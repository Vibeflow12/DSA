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

    def printList(self):
        cur = self.head
        res = []
        while cur:
            res.append(str(cur.val))
            cur = cur.next
        if res:
            print(" ".join(res))
        else:
            print()


"""
    Implement only the class below.
"""


class MyLinkedList:
    def __init__(self, head):
        # Your code here
        self.head = head

    def get(self, index):
        # Your code here
        temp = self.head

        if temp == None:
            return -1

        if index < 0:
            return -1

        for i in range(0, index):
            if temp == None:
                return -1
            else:
                temp = temp.next

        if temp == None:
            return -1

        return temp.val

    def addAtHead(self, val):
        # Your code here

        # create new node
        new_node = Node(val)

        # connect new node to head
        new_node.next = self.head

        # point new node as head
        self.head = new_node

    def addAtTail(self, val):
        # Your code here
        new_node = Node(val)

        if self.head == None:
            self.head = new_node
            return

        temp = self.head

        while temp.next != None:
            temp = temp.next

        temp.next = new_node

    def addAtIndex(self, index, val):
        # Your code here

        if index < 0:
            index = 0

        temp = self.head
        length = 0

        while temp != None:
            length += 1
            temp = temp.next

        if index > length:
            return

        if index == 0:
            self.addAtHead(val)
            return

        if index == length:
            self.addAtTail(val)
            return

        new_node = Node(val)

        temp = self.head

        for i in range(0, index - 1):
            temp = temp.next

        new_node.next = temp.next
        temp.next = new_node

    def deleteAtIndex(self, index):
        # Your code here
        #
        if index < 0:
            return

        if self.head == None:
            return

        if index == 0:
            self.head = self.head.next
            return

        temp = self.head
        length = 0

        while temp != None:
            length += 1
            temp = temp.next

        if index >= length:
            return

        temp = self.head

        for i in range(0, index - 1):
            temp = temp.next

        temp.next = temp.next.next

    def getHead(self):
        # Your code here
        return self.head


def main():
    # Fast I/O
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    iterator = iter(input_data)

    n = int(next(iterator))

    ll = LinkedList()
    ll.build(n, iterator)

    my = MyLinkedList(ll.head)

    Q = int(next(iterator))

    for _ in range(Q):
        type_of_query = int(next(iterator))
        if type_of_query == 0:
            index = int(next(iterator))
            print(my.get(index))
        elif type_of_query == 1:
            val = int(next(iterator))
            my.addAtHead(val)
        elif type_of_query == 2:
            val = int(next(iterator))
            my.addAtTail(val)
        elif type_of_query == 3:
            index = int(next(iterator))
            val = int(next(iterator))
            my.addAtIndex(index, val)
        else:
            index = int(next(iterator))
            my.deleteAtIndex(index)

    ll.head = my.getHead()
    ll.printList()


if __name__ == "__main__":
    main()


# https://codeforces.com/group/DNruwPkRNA/contest/739812/problem/K
#
# TIME COMPLEXITY
#
# __init__              O(1)
# get(idx)              O(N)
# addAtHead(val)        O(1)
# addAtTail(val)        O(N)
# addAtIndex(idx,val)   O(N)
# deleteAtIndex(idx)    O(N)
# getHead()             O(1)
#
# OVER ALL - O(N)
#
# SPCAE COMPLEXITY
#
# O(1)
