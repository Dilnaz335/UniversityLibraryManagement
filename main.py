from book import Book

books = []


def add_book():
    book_id = input("Кітап ID: ").strip()
    if any(book.book_id == book_id for book in books):
        print("Мұндай ID бар!")
        return

    title = input("Кітап атауы: ").strip()
    author = input("Автор: ").strip()
    try:
        year = int(input("Шыққан жылы: "))
    except ValueError:
        print("Жыл бүтін сан болуы керек!")
        return

    books.append(Book(book_id, title, author, year))
    print("Кітап сәтті қосылды!")


def show_books():
    if not books:
        print("Кітапхана қоры бос!")
        return
    for book in books:
        print(book.display())


def search_book():
    query = input("Кітап ID немесе атауын енгізіңіз: ").strip().lower()

    for b in books:
        if (b.book_id.lower() == query or
                query in b.title.lower()):
            print(b.display())
            return

    print("Кітап табылмады!")


def borrow_book():
    book_id = input("Берілетін кітап ID: ").strip()
    for book in books:
        if book.book_id == book_id:
            if not book.is_available:
                print("Бұл кітап қазір қолжетімді емес!")
                return
            borrower = input("Оқырманның аты-жөні: ").strip()
            if not borrower:
                print("Оқырман аты бос болмауы керек!")
                return
            book.is_available = False
            book.borrower = borrower
            print("Кітап оқырманға берілді!")
            return
    print("Кітап табылмады!")


def return_book():
    book_id = input("Қайтарылатын кітап ID: ").strip()
    for book in books:
        if book.book_id == book_id:
            if book.is_available:
                print("Бұл кітап кітапханада тұр, қайтару қажет емес!")
                return
            book.is_available = True
            book.borrower = None
            print("Кітап кітапханаға қайтарылды!")
            return
    print("Кітап табылмады!")


def count_available_books():
    available = sum(1 for book in books if book.is_available)
    print(f"Қолжетімді кітап саны: {available}")


def menu():
    while True:
        print("\n===== UNIVERSITY LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Кітап қосу")
        print("2. Барлық кітапты көрсету")
        print("3. Кітапты ID бойынша іздеу")
        print("4. Кітапты оқырманға беру")
        print("5. Кітапты қайтару")
        print("6. Қолжетімді кітап санын есептеу")
        print("0. Шығу")
        choice = input("Таңдауыңыз: ").strip()

        if choice == "1":
            add_book()
        elif choice == "2":
            show_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            borrow_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            count_available_books()
        elif choice == "0":
            print("Бағдарлама аяқталды.")
            break
        else:
            print("Қате таңдау! Қайта енгізіңіз.")


if __name__ == "__main__":
    menu()
