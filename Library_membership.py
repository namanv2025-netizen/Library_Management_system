class BorrowLimitExceeded(Exception):
    pass
class Member:
    def __init__(self, member_id, name, membership_type):
        self.member_id = member_id
        self.name = name
        self.membership_type = membership_type
        self.__borrowed_books = 0
    def get_borrowed_books(self):
        return self.__borrowed_books
    def set_borrowed_books(self, books):
        self.__borrowed_books = books
class RegularMember(Member):
    limit = 3
    def __init__(self, member_id, name):
        super().__init__(member_id, name, "Regular")
    def borrow_book(self, books):
        if books > self.limit:
            raise BorrowLimitExceeded("Regular Member can borrow a maximum of 3 books.")
        self.set_borrowed_books(books)
    def return_book(self, books):
        current = self.get_borrowed_books()
        if books > current:
            self.set_borrowed_books(0)
        else:
            self.set_borrowed_books(current - books)
    def display_details(self):
        print("\n----------- MEMBER DETAILS -----------")
        print("Member ID:", self.member_id)
        print("Name:", self.name)
        print("Membership Type:", self.membership_type)
        print("Borrowed Books:", self.get_borrowed_books())
        print("Remaining Borrow Limit:", self.limit - self.get_borrowed_books())
class PremiumMember(Member):
    limit = 10
    def __init__(self, member_id, name):
        super().__init__(member_id, name, "Premium")
    def borrow_book(self, books):
        if books > self.limit:
            raise BorrowLimitExceeded("Premium Member can borrow a maximum of 10 books.")
        self.set_borrowed_books(books)
    def return_book(self, books):
        current = self.get_borrowed_books()
        if books > current:
            self.set_borrowed_books(0)
        else:
            self.set_borrowed_books(current - books)
    def display_details(self):
        print("\n----------- MEMBER DETAILS -----------")
        print("Member ID:", self.member_id)
        print("Name:", self.name)
        print("Membership Type:", self.membership_type)
        print("Borrowed Books:", self.get_borrowed_books())
        print("Remaining Borrow Limit:", self.limit - self.get_borrowed_books())
members = []

n = int(input("Enter number of members: "))

for i in range(n):

    member_id = input("Member ID: ")
    name = input("Name: ")
    membership_type = input("Membership Type (Regular/Premium): ")

    books_to_borrow = int(input("Books to Borrow: "))

    try:

        if membership_type.lower() == "regular":

            member = RegularMember(member_id, name)
            member.borrow_book(books_to_borrow)

        elif membership_type.lower() == "premium":

            member = PremiumMember(member_id, name)
            member.borrow_book(books_to_borrow)

            books_to_return = int(input("Books to Return: "))
            member.return_book(books_to_return)

        else:
            print("Invalid Membership Type")
            continue

        members.append(member)

    except BorrowLimitExceeded as e:
        print("BorrowLimitExceeded:", e)


print("\n----------- MEMBER DETAILS -----------")

for member in members:
    member.display_details()