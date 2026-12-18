total_books = 200

issued_books = int(input("Enter number of books issued: "))
returned_books = int(input("Enter number of books returned: "))

available_books = total_books - issued_books + returned_books

print("\n=== LIBRARY BOOKS DETAILS")

print("Total Books : ",total_books)
print("Issued Books : ", issued_books - returned_books)
print("Returned Books : ", returned_books)
print("Available Books :", available_books)