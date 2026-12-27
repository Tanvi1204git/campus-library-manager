# main.py
from models import Book, Magazine, DVD, Member, LibraryItem


def main():
    book = Book("Python 101", 1, "A. Rao")
    magazine = Magazine("Tech Today", 2, 12)
    dvd = DVD("Learning Python", 3, 120)

    alice = Member("Alice", 101)
    bob = Member("Bob", 102, max_items=1)

    print("LIBRARY ITEM DEMO")
    print("-----------------")

    try:
        alice.borrow(book)
        print("Alice borrowed:", book.describe())
        bob.borrow(book)
    except ValueError as e:
        print("Could not borrow:", e)

    try:
        bob.borrow(magazine)
        print("Bob borrowed:", magazine.describe())
        bob.borrow(dvd)
    except ValueError as e:
        print("Borrow limit message:", e)

    try:
        alice.return_item(dvd)
    except ValueError as e:
        print("Return message:", e)

    # Bob returns the magazine so Alice can borrow it.
    bob.return_item(magazine)
    alice.borrow(magazine)
    alice.borrow(dvd)
    print("Alice's borrowed items:", alice.borrowed_titles())

    print("\nLATE FEES FOR 3 DAYS")
    for item in [book, magazine, dvd]:
        print(item.describe(), "-> late fee: Rs", item.late_fee(3))

    for item in [book, magazine, dvd]:
        fee = alice.return_item(item, days_late=3)
        print(f"Alice returned {item.title}; late fee: Rs {fee}")

    print("\nENCAPSULATION")
    try:
        print(book.__available)
    except AttributeError as e:
        print("Private availability cannot be accessed directly:", type(e).__name__)

    print("Book availability using is_available():", book.is_available())
    print("Alice's borrowed items after returns:", alice.borrowed_titles())
    print("\nTotal items created:", LibraryItem.total_items)


if __name__ == "__main__":
    main()
