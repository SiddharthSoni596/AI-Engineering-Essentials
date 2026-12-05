# Library Management System – LLD

## Use Case 1: Search Books

### Requirements
1. Library members should be able to search books by:
   - Title
   - Author
   - Subject category
   - Publication date
2. Multiple search criteria should be supported together.
3. Search should return a list of matching books.

### Classes Discovered

1. **Book**
   - Stores book metadata.
   - Attributes: bookId, title, subject, publicationDate.

2. **Author**
   - Stores author information.
   - Attributes: authorId, firstName, lastName.

3. **BookItem**
   - Represents an individual physical copy of a book.
   - Attributes: barcode.

4. **Rack**
   - Represents the physical location of book copies.
   - Attributes: rackNumber, location.

5. **SearchCriteria**
   - Holds optional search parameters.
   - Attributes: title, author, subject, publicationDate.

6. **Search (Interface)**
   - Defines the search contract.
   - Method: search(criteria) -> List[Book].

7. **Catalog**
   - Implements the Search interface.
   - Maintains the collection of books.
   - Performs search based on supplied criteria.

### Relationships

- Book has a many-to-many relationship with Author.
- Book has a one-to-many relationship with BookItem.
- Rack has a one-to-many relationship with BookItem.
- Catalog maintains a collection of Book objects.
- Catalog implements the Search interface.

### Design Decisions

1. No separate BookSearch class is required.
2. Search logic belongs to Catalog for our current requirements.
3. SearchCriteria supports combined search conditions.
4. BookItem is associated with Book, not inherited from it.
5. Search returns Book objects rather than individual physical copies.

### Interaction Flow

Member -> Search Interface -> Catalog -> Matching Books -> Member

### Future Considerations

- In-memory search versus database-backed search.
- Search indexing and query optimisation.
- Strategy Pattern for advanced search mechanisms.