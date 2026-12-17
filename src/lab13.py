class EmptyStackError(IndexError):
    """Виняток, який виникає при спробі взяти елемент із порожнього стека."""


class Stack:
    """Стек (LIFO): останній доданий елемент виймається першим."""

    def __init__(self, items=None):
        """Створює стек. Необов'язковий список items задає початкові елементи (останній стає вершиною)."""
        self._items = list(items) if items is not None else []

    def push(self, item):
        """Кладе елемент на вершину стека."""
        self._items.append(item)

    def pop(self):
        """Видаляє елемент з вершини та повертає його. Для порожнього стека викидає EmptyStackError."""
        if self.is_empty():
            raise EmptyStackError("Неможливо виконати pop: стек порожній.")
        return self._items.pop()

    def peek(self):
        """Повертає елемент з вершини, не видаляючи його. Для порожнього стека викидає EmptyStackError."""
        if self.is_empty():
            raise EmptyStackError("Неможливо виконати peek: стек порожній.")
        return self._items[-1]

    def is_empty(self):
        """Повертає True, якщо у стеку немає елементів."""
        return not self._items

    def size(self):
        """Повертає кількість елементів у стеку."""
        return len(self._items)

    def __len__(self):
        return self.size()

    def __repr__(self):
        return f"Stack({self._items!r})"
