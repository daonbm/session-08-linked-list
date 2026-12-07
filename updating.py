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

    def update_at(self, index, new_data):
        """Sửa giá trị phần tử tại vị trí index (0-based) - O(n)"""
        if index < 0 or self.head is None:
            print("Không thể sửa: vị trí không hợp lệ hoặc danh sách rỗng\n")
            return False

        current = self.head
        current_index = 0

        while current is not None and current_index < index:
            current = current.next
            current_index += 1

        if current is None:
            print("Không thể sửa: vị trí vượt quá kích thước danh sách\n")
            return False

        current.data = new_data
        return True

    def update_value(self, old_data, new_data, all_occurrences=False):
        """Sửa phần tử có giá trị old_data thành new_data - O(n)"""
        current = self.head
        updated = False

        while current is not None:
            if current.data == old_data:
                current.data = new_data
                updated = True
                if not all_occurrences:
                    break
            current = current.next

        if not updated:
            print(f"Không tìm thấy giá trị {old_data} để sửa\n")
        return updated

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


# Dữ liệu mẫu đơn giản với phần tử số để kiểm thử sửa phần tử
ll = LinkedList()
for value in [10, 20, 30, 20, 50]:
    ll.append(value)

print("Danh sách ban đầu:")
ll.display()  # Mong đợi: 10 -> 20 -> 30 -> 20 -> 50

# 1. Sửa phần tử theo vị trí (index = 2: đổi 30 -> 35)
ll.update_at(2, 35)
print("Sau khi sửa tại index = 2 thành 35:")
ll.display()  # Mong đợi: 10 -> 20 -> 35 -> 20 -> 50

# 2. Sửa lần xuất hiện đầu tiên của giá trị 20 -> 200
ll.update_value(20, 200)
print("Sau khi sửa giá trị 20 đầu tiên thành 200:")
ll.display()  # Mong đợi: 10 -> 200 -> 35 -> 20 -> 50

# 3. Sửa tất cả phần tử có giá trị 20 -> 999
ll.update_value(20, 999, all_occurrences=True)
print("Sau khi sửa tất cả giá trị 20 thành 999:")
ll.display()  # Mong đợi: 10 -> 200 -> 35 -> 999 -> 50

print("Số lượng:", ll.count())  # Mong đợi: 5 (sửa không làm đổi số lượng node)