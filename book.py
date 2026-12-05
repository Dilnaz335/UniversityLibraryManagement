class Book:
    def __init__(self, book_id, title, author, year):
        self.book_id = str(book_id)
        self.title = title
        self.author = author
        self.year = int(year)
        self.is_available = True
        self.borrower = None

    def display(self):
        status = "Қолжетімді" if self.is_available else f"Берілген (оқырман: {self.borrower})"
        return (
            f"ID: {self.book_id}, Атауы: {self.title}, "
            f"Авторы: {self.author}, Жылы: {self.year}, Статусы: {status}"
        )
