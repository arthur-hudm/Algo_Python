class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def prepend(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self._size += 1

    def pop_first(self):
        if self.head is None:
            raise IndexError("pop_first from empty LinkedList")
        value = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value

    def pop(self):
        if self.head is None:
            raise IndexError("pop from empty LinkedList")
        if self.head is self.tail:
            value = self.head.data
            self.head = None
            self.tail = None
            self._size -= 1
            return value
        current = self.head
        while current.next is not self.tail:
            current = current.next
        value = self.tail.data
        current.next = None
        self.tail = current
        self._size -= 1
        return value

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def __len__(self):
        return self._size

    def __str__(self):
        return " -> ".join(str(item) for item in self.to_list())


if __name__ == '__main__':
    linked_list = LinkedList()
    linked_list.append(10)
    linked_list.append(20)
    linked_list.pop_first()
    linked_list.prepend(5)
    linked_list.append(40)
    linked_list.pop()
    print(f"Linked list: {linked_list}")
