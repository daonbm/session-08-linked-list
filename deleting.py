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

    def delete_value(self, target):
        """Xóa node đầu tiên có giá trị bằng target - O(n)"""
        if self.head is None:
            print("Danh sách rỗng, không thể xóa\n")
            return False

        # Trường hợp node cần xóa là head
        if self.head.data == target:
            self.head = self.head.next
            return True

        prev = self.head
        current = self.head.next

        while current is not None:
            if current.data == target:
                prev.next = current.next
                return True
            prev = current
            current = current.next

        print(f"Không tìm thấy giá trị {target} để xóa\n")
        return False

    def delete_at(self, index):
        """Xóa node tại vị trí index (0-based) - O(n)"""
        if index < 0 or self.head is None:
            print("Không thể xóa: vị trí không hợp lệ hoặc danh sách rỗng\n")
            return False

        # Trường hợp xóa node đầu tiên (index = 0)
        if index == 0:
            self.head = self.head.next
            return True

        prev = self.head
        current = self.head.next
        current_index = 1

        while current is not None and current_index < index:
            prev = current
            current = current.next
            current_index += 1

        if current is None:
            print("Không thể xóa: vị trí vượt quá kích thước danh sách\n")
            return False

        prev.next = current.next
        return True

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


# Dữ liệu mẫu đơn giản với phần tử số để kiểm thử xóa phần tử
ll = LinkedList()
for value in [10, 20, 30, 40, 50]:
    ll.append(value)

print("Danh sách ban đầu:")
ll.display()  # Mong đợi: 10 -> 20 -> 30 -> 40 -> 50

# 1. Xóa theo giá trị (xóa 10 ở đầu danh sách)
ll.delete_value(10)
print("Sau khi xóa giá trị 10:")
ll.display()  # Mong đợi: 20 -> 30 -> 40 -> 50

# 2. Xóa theo giá trị ở giữa (xóa 30)
ll.delete_value(30)
print("Sau khi xóa giá trị 30:")
ll.display()  # Mong đợi: 20 -> 40 -> 50

# 3. Xóa theo vị trí (xóa phần tử cuối cùng tại index = 2)
ll.delete_at(2)
print("Sau khi xóa tại index = 2:")
ll.display()  # Mong đợi: 20 -> 40

print("Số lượng còn lại:", ll.count())  # Mong đợi: 2