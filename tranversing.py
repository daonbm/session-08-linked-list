class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def display(self):
        if self.head is None:
            print("Danh sách rỗng\n")
            return

        elements = []
        current = self.head
        while current is not None:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) + "\n")

    def count(self):
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total


# Dữ liệu mẫu đơn giản với phần tử số để kiểm thử
ll = LinkedList()
ll.display()
print("Số lượng:", ll.count())  # Mong đợi: 0

ll.append(10)
ll.display()
print("Số lượng:", ll.count())  # Mong đợi: 1

ll.append(25)
ll.append(40)
ll.append(99)
ll.display()
print("Số lượng:", ll.count())  # Mong đợi: 4