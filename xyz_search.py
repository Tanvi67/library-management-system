
books = ["Python Programming", "Data Structures",
         "Computer Networks", "Operating Systems"]

def search_book(keyword):
    for book in books:
        if keyword.lower() in book.lower():
            print("Book found:", book)
            return
    print("Book not found")

keyword = input("Enter book name: ")
search_book(keyword)
