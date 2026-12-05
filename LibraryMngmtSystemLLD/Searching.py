from abc import ABC, abstractmethod
from datetime import date

from typing_extensions import Optional


class Author :
    def __init__(self,firstName,lastName,authorId):
        self.firstName = firstName
        self.lastName = lastName
        self.authorId = authorId
    def __str__(self):
        return f"Author({self.firstName},{self.lastName},{self.authorId})"

class Rack:
    def __init__(self,number):
        self.number = number

class Book:
    def __init__(self,isbn,title,subject,publication_date,authors : Optional[list[Author]] = None):
        self.isbn : str = isbn
        self.title : str = title
        self.subject : str = subject
        self.publicationDate : date = publication_date
        self.authors : list[Author]  = authors
    def __str__(self):
        return f"Book({self.title},{self.subject},{self.publicationDate},{self.authors},{self.isbn})"

class BookItem:
    def __init__(self,barcode):
        self.barcode = barcode

class SearchCriteria:
    def __init__(
            self,
            title: Optional[str] = None,
            subject: Optional[str] = None,
            author: Optional[Author] = None,
            publication_date: Optional[date] = None
    ):
        self.title = title
        self.subject = subject
        self.author = author
        self.publicationDate = publication_date

class Search(ABC):
    @abstractmethod
    def search(self,search_criteria : SearchCriteria) -> list[Book]:
        pass

class Catalog(Search):
    def __init__(self,books):
        self.books : list[Book] = books
    def search(self, search_criteria : SearchCriteria) -> list[Book]:
        found = []
        for book in self.books:
            if self._matched(book,search_criteria):
                found.append(book)
        return found

    def _matched(self, book: Book, search: SearchCriteria) -> bool:
        if search.title and book.title != search.title:
            return False
        if search.subject and book.subject != search.subject:
            return False
        if search.publicationDate and book.publicationDate != search.publicationDate:
            return False
        if search.author :
            if not any(a.authorId == search.author.authorId for a in book.authors):
                return False
        return True

if __name__ == '__main__':
    books = [
        Book("B101", "Clean Code", "Programming", date.fromisoformat("2008-08-01"),[Author("Alpha","Beta",authorId=1)]),
        Book("B102", "Design Patterns", "Programming", date.fromisoformat("1994-10-21"),[Author("Alpha","Beta",authorId=1),Author("Gamma","Theta",authorId=2)]),
        Book("B103", "The Alchemist", "Fiction", date.fromisoformat("1988-01-01"),[Author("Zeta","fetta",authorId=3)])
    ]
    cat = Catalog(books=books)
    ans = cat.search(search_criteria=SearchCriteria(subject="Programming",title="Clean Code"))
    for each in ans:
        print(each)

        
        
        
        