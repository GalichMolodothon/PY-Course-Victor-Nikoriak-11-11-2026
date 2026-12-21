from __future__ import annotations

import json


class Book:
    books_count: int = 0
    books_count_ignore_duplicate: int = 0

    def __init__(self, name: str, year: int, author: Author) -> None:
        self.name = name
        self.year = year
        self.author = author
        Book.books_count += 1
        Book.books_count_ignore_duplicate += 1

    def __repr__(self) -> str:
        author_name = self.author.name if hasattr(self.author, "name") else self.author
        return f"Book({self.name!r}, {self.year}, author={author_name!r})"

    #AI - help with compare and set validation
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Book):
            return NotImplemented
        return (self.name, self.author) == (other.name, other.author)

    # AI - help with compare and set validation
    def __hash__(self) -> int:
        return hash((self.name, self.author))


class Author:
    def __init__(self, name: str, country: str | None = None, birthday: str | None = None) -> None:
        self.name = name
        self.country = country
        self.birthday = birthday
        self.books: set[Book] = set()

    def write_new_book(self, name: str, year: int) -> Book:
        new_book = Book(name, year, self)
        self.books.add(new_book)

        return new_book

    def __repr__(self) -> str:
        return (
            f"Author({self.name!r}, country={self.country!r}, "
            f"birthday={self.birthday!r}, books_count={len(self.books)})"
        )

    # AI - help with compare and set validation
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Author):
            return NotImplemented
        return (self.name, self.country, self.birthday) == (
            other.name,
            other.country,
            other.birthday,
        )

    # AI - help with compare and set validation
    def __hash__(self) -> int:
        return hash((self.name, self.country, self.birthday))

    @property
    def get_books(self):
        return self.books

class Library:
    def __init__(self, name: str) -> None:
        self.name = name
        self.books: set[Book] = set()
        self.authors: set[Author] = set()

    def add_new_book(self, book: Book) -> None:
        if book in self.books:
            Book.books_count_ignore_duplicate -= 1
            raise ValueError(f"Book {book.name!r} by {book.author.name!r} already exists in library.")
        self.books.add(book)
        self.authors.add(book.author)

    def group_by_author(self, author: Author) -> list[Book]:
        return [book for book in self.books if book.author == author]

    def group_by_year(self, year: int) -> list[Book]:
        return [book for book in self.books if book.year == year]


if __name__ == "__main__":
    try:
        with open("books.json", encoding="utf-8") as f:
            books = json.load(f)
    except (FileNotFoundError, NameError) as e:
        raise FileNotFoundError(f"The books file {e.filename} not found")

    by_author = {}
    library_data = Library("new library")
    for book_data in books:
        author_key = (
            book_data["author"],
            book_data.get("country"),
            book_data.get("author_birth_date"),
        )
        author = by_author.get(author_key)
        if author is None:
            author = Author(book_data["author"], book_data["country"], book_data["author_birth_date"])
            by_author[author_key] = author
        try:
            book = author.write_new_book(book_data["title"], book_data["year"])

            library_data.add_new_book(book)
        except (ValueError, KeyError) as e:
            print("===Exist book Strat===")
            print(e)#Book 'Бог-император Дюны' by 'Фрэнк Гербер' already exists in library.
            print("===Exist book End===")

    print("Created books:", Book.books_count)#Created books: 15
    print("Created books without duplicates:", Book.books_count_ignore_duplicate)#Created books without duplicates: 14
    print("Authors in the Library:", len(library_data.authors))#Authors in the Library: 8
    for author in library_data.authors:
        print(author)
        """
        Author('Джейн Остин', country='Великобритания', birthday='1775-12-16', books_count=2)
        Author('Рэй Брэдбери', country='США', birthday='1920-08-22', books_count=2)
        Author('Фредерик Браун', country='США', birthday='1906-09-29', books_count=1)
        Author('Харуки Мураками', country='Япония', birthday='1949-01-12', books_count=2)
        Author('Фрэнк Гербер', country='Италия', birthday='1920-10-08', books_count=1)
        Author('Джордж Оруэлл', country='Великобритания', birthday='1903-06-25', books_count=2)
        Author('Габриэль Гарсиа Маркес', country='Колумбия', birthday='1927-03-06', books_count=2)
        Author('Умберто Эко', country='Италия', birthday='1932-01-05', books_count=2)
        """

    sample_author = by_author[("Джордж Оруэлл", "Великобритания", "1903-06-25")]
    print("Books Оруэлла:", library_data.group_by_author(sample_author))#Books Оруэлла: [Book('Скотный двор', 1945, author='Джордж Оруэлл'), Book('1984', 1949, author='Джордж Оруэлл')]
    print("Books 1967 year:", library_data.group_by_year(1967))#Books 1967 year: [Book('Сто лет одиночества', 1967, author='Габриэль Гарсиа Маркес')]
    print("Books 1981 year:", library_data.group_by_year(1981))#Books 1981 year: [Book('Бог-император Дюны', 1981, author='Фрэнк Гербер'), Book('Хроника объявленной смерти', 1981, author='Габриэль Гарсиа Маркес')]
