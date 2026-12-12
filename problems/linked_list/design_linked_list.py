import sys

from problems.linked_list.Delete_the_Middle_Node_of_a_Linked_List import head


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
        self.head = None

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
        pass

    def deleteAtIndex(self, index):
        # Your code here
        pass

    def getHead(self):
        # Your code here
        return None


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
