# Library Manager

A Python 3.12+ object-oriented library borrowing demo. It uses an abstract parent class, inheritance, polymorphism, encapsulation, class attributes, and exception handling.

## Files

- `models.py` — LibraryItem, Book, Magazine, DVD, and Member classes.
- `main.py` — demonstration of borrowing, returning, late fees, and error handling.
- `output.txt` — console output from running the program.

## How to run

```bash
python3 main.py
```

On Windows:

```bash
python main.py
```

## Reflection

Q.1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

LibraryItem is abstract because it defines common item behaviour but does not specify one universal late-fee rate. Every child class must implement `late_fee()`. If DVD does not implement this method, DVD also remains abstract and Python raises a `TypeError` when we try to create a DVD object.

Q.2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?

Reading `item.__available` from outside the class raises an `AttributeError` because the attribute is name-mangled to help protect it from direct access. We use `is_available()` because it provides a clear, controlled way to check availability without exposing the private attribute.

Q.3. What is the difference between LibraryItem.total_items and self.title?

`LibraryItem.total_items` is a class attribute shared by all library item objects, so it tracks the total number of items created. `self.title` is an instance attribute, meaning each object stores its own title.
