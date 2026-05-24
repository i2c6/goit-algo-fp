class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        if not self.head:
            self.head = Node(data)
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = Node(data)

    def print_list(self):
        cur = self.head
        while cur:
            print(cur.data, end=" -> ")
            cur = cur.next
        print("None")

    def reverse(self):
        prev = None
        cur = self.head
        while cur:
            next_node = cur.next
            cur.next = prev
            prev = cur
            cur = next_node
        self.head = prev

    def insertion_sort(self):
        sorted_head = None
        cur = self.head
        while cur:
            next_node = cur.next
            if sorted_head is None or sorted_head.data >= cur.data:
                cur.next = sorted_head
                sorted_head = cur
            else:
                temp = sorted_head
                while temp.next and temp.next.data < cur.data:
                    temp = temp.next
                cur.next = temp.next
                temp.next = cur
            cur = next_node
        self.head = sorted_head

def merge_sorted_lists(l1, l2):
    dummy = Node()
    tail = dummy
    h1, h2 = l1.head, l2.head

    while h1 and h2:
        if h1.data < h2.data:
            tail.next = h1
            h1 = h1.next
        else:
            tail.next = h2
            h2 = h2.next
        tail = tail.next

    tail.next = h1 or h2

    merged_list = LinkedList()
    merged_list.head = dummy.next
    return merged_list


if __name__ == "__main__":
    ll = LinkedList()
    for val in [4, 2, 5, 1, 3]:
        ll.append(val)

    print("Original:")
    ll.print_list()

    ll.reverse()
    print("Reversed:")
    ll.print_list()

    ll.insertion_sort()
    print("Sorted:")
    ll.print_list()

    ll2 = LinkedList()
    for val in [2, 6, 7]:
        ll2.append(val)
    ll2.insertion_sort()

    print("Merged with another sorted list [2, 6, 7]:")
    merged = merge_sorted_lists(ll, ll2)
    merged.print_list()
