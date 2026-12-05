import unittest
from book import Book


class TestBook(unittest.TestCase):
    def test_book_creation(self):
        book = Book("B101", "Python негіздері", "A. Ахметов", 2023)
        self.assertEqual(book.book_id, "B101")
        self.assertEqual(book.title, "Python негіздері")
        self.assertTrue(book.is_available)
        self.assertIsNone(book.borrower)

    def test_book_display(self):
        book = Book("B102", "Алгоритмдер", "B. Ерланов", 2022)
        result = book.display()
        self.assertIn("Алгоритмдер", result)
        self.assertIn("Қолжетімді", result)

    def test_borrow_and_return_state(self):
        book = Book("B103", "Деректер қоры", "C. Нұрлан", 2024)
        book.is_available = False
        book.borrower = "Айдана"
        self.assertFalse(book.is_available)
        self.assertEqual(book.borrower, "Айдана")
        book.is_available = True
        book.borrower = None
        self.assertTrue(book.is_available)
        self.assertIsNone(book.borrower)


if __name__ == "__main__":
    unittest.main()
