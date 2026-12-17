import unittest

from src.lab13 import EmptyStackError, Stack


class TestStackCreate(unittest.TestCase):
    """Створення стека."""

    def test_new_stack_is_empty(self):
        self.assertTrue(Stack().is_empty())
        self.assertEqual(Stack().size(), 0)

    def test_create_from_list(self):
        stack = Stack([1, 2, 3])
        self.assertEqual(stack.size(), 3)
        self.assertEqual(stack.peek(), 3)

    def test_initial_list_is_copied(self):
        data = [1, 2]
        stack = Stack(data)
        stack.push(3)
        self.assertEqual(data, [1, 2])


class TestStackPush(unittest.TestCase):
    """Метод push."""

    def setUp(self):
        self.stack = Stack()

    def test_push_one(self):
        self.stack.push(5)
        self.assertEqual(self.stack.size(), 1)
        self.assertFalse(self.stack.is_empty())

    def test_push_changes_top(self):
        self.stack.push(1)
        self.stack.push(2)
        self.assertEqual(self.stack.peek(), 2)

    def test_push_different_types(self):
        for value in (1, "a", None, [1, 2], (3, 4), 2.5):
            with self.subTest(value=value):
                self.stack.push(value)
                self.assertIs(self.stack.peek(), value)


class TestStackPop(unittest.TestCase):
    """Метод pop."""

    def setUp(self):
        self.stack = Stack([10, 20, 30])

    def test_pop_returns_top(self):
        self.assertEqual(self.stack.pop(), 30)

    def test_pop_removes_top(self):
        self.stack.pop()
        self.assertEqual(self.stack.size(), 2)
        self.assertEqual(self.stack.peek(), 20)

    def test_lifo_order(self):
        result = [self.stack.pop() for _ in range(3)]
        self.assertEqual(result, [30, 20, 10])
        self.assertTrue(self.stack.is_empty())

    def test_pop_empty_raises(self):
        with self.assertRaises(EmptyStackError):
            Stack().pop()

    def test_pop_after_emptying_raises(self):
        for _ in range(3):
            self.stack.pop()
        with self.assertRaises(EmptyStackError):
            self.stack.pop()


class TestStackPeek(unittest.TestCase):
    """Метод peek."""

    def test_peek_returns_top(self):
        self.assertEqual(Stack([1, 2, 3]).peek(), 3)

    def test_peek_does_not_remove(self):
        stack = Stack([1, 2])
        stack.peek()
        stack.peek()
        self.assertEqual(stack.size(), 2)

    def test_peek_empty_raises(self):
        with self.assertRaises(EmptyStackError):
            Stack().peek()

    def test_error_message(self):
        with self.assertRaisesRegex(EmptyStackError, "порожній"):
            Stack().peek()

    def test_error_is_index_error(self):
        self.assertTrue(issubclass(EmptyStackError, IndexError))


class TestStackHelpers(unittest.TestCase):
    """Допоміжні методи: is_empty, size, len, repr."""

    def test_is_empty_after_push_and_pop(self):
        stack = Stack()
        stack.push(1)
        self.assertFalse(stack.is_empty())
        stack.pop()
        self.assertTrue(stack.is_empty())

    def test_len(self):
        self.assertEqual(len(Stack([1, 2, 3])), 3)

    def test_repr(self):
        self.assertEqual(repr(Stack([1, 2])), "Stack([1, 2])")

    def test_stacks_are_independent(self):
        a, b = Stack(), Stack()
        a.push(1)
        self.assertTrue(b.is_empty())


def suite():
    """Тестовий набір, який збирає всі класи тестів у потрібному порядку."""
    loader = unittest.TestLoader()
    result = unittest.TestSuite()
    for case in (TestStackCreate, TestStackPush, TestStackPop, TestStackPeek, TestStackHelpers):
        result.addTests(loader.loadTestsFromTestCase(case))
    return result


if __name__ == "__main__":
    unittest.TextTestRunner(verbosity=2).run(suite())
