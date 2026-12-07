class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def prepend(self, data):
        """Thêm phần tử vào đầu danh sách - O(1)"""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def append(self, data):
        """Thêm phần tử vào cuối danh sách - O(n)"""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def insert_at(self, index, data):
        """Thêm phần tử tại vị trí index (0-based) - O(n)"""
        if index < 0:
            print("Vị trí không hợp lệ")
            return

        if index == 0:
            self.prepend(data)
            return

        new_node = Node(data)
        current = self.head
        current_index = 0

        while current is not None and current_index < index - 1:
            current = current.next
            current_index += 1

        if current is None:
            print("Vị trí vượt quá kích thước danh sách")
            return

        new_node.next = current.next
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


# Dữ liệu mẫu đơn giản với phần tử số để kiểm thử thêm phần tử
ll = LinkedList()
ll.display()
print("Số lượng:", ll.count())  # Mong đợi: 0

# 1. Thêm vào cuối
ll.append(20)
ll.append(30)
ll.display()  # Mong đợi: 20 -> 30

# 2. Thêm vào đầu
ll.prepend(10)
ll.display()  # Mong đợi: 10 -> 20 -> 30

# 3. Thêm vào giữa (vị trí index = 2)
ll.insert_at(2, 25)
ll.display()  # Mong đợi: 10 -> 20 -> 25 -> 30
print("Số lượng:", ll.count())  # Mong đợi: 4