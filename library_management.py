def add_book():
    book_id = input("Enter Book ID: ")

    with open("books.csv", "r") as file:
        next(file)

        for line in file:
            data = line.strip().split(",")

            if data[0] == book_id:
                print("Book ID Already Exists!")
                return

    book_name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")
    category = input("Enter Category: ")

    while True:
        total_copies = int(input("Enter Total Copies: "))
        available_copies = total_copies

        if total_copies >= 0:
            break

        print("Quantity cannot be negative!")

    with open("books.csv", "a") as file:
        file.write(f"{book_id},{book_name},{author},{category},{available_copies},{total_copies}\n")

    print("Book Added Successfully!")

def view_books():
    with open("books.csv", "r") as file:
        next(file)
        count = 0

        for line in file:

            if line.strip() == "":
                continue

            count += 1

            book_id, book_name, author, category, available_copies, total_copies = line.strip().split(",")

            print("Book ID  :", book_id)
            print("Book Name:", book_name)
            print("Author   :", author)
            print("Category :", category)
            print("Available :", available_copies)
            print("Total     :", total_copies)

            if int(available_copies) > 0:
                print("Status   : Available")
            else:
                print("Status   : Out Of Stock")

            print()

    print("\nTotal Books in Library:", count)
    print("-" * 35)

def search_book():
    book_id = input("Enter Book ID to Search: ")

    with open("books.csv", "r") as file:
        next(file)

        for line in file:
            data = line.strip().split(",")

            if data[0] == book_id:

                print("\n" + "=" * 35)
                print("         BOOK DETAILS")
                print("=" * 35)

                print("Book ID  :", data[0])
                print("Book Name:", data[1])
                print("Author   :", data[2])
                print("Category :", data[3])
                print("Available :", data[4])
                print("Total     :", data[5])

                print("=" * 35)

                return

    print("Book Not Found!")

def search_book_name():
    book_name = input("Enter Book Name to Search: ")

    with open("books.csv", "r") as file:
        next(file)

        for line in file:
            data = line.strip().split(",")

            if data[1].lower() == book_name.lower():

                print("\n" + "=" * 35)
                print("         BOOK DETAILS")
                print("=" * 35)

                print("Book ID  :", data[0])
                print("Book Name:", data[1])
                print("Author   :", data[2])
                print("Category :", data[3])
                print("Available :", data[4])
                print("Total     :", data[5])

                print("=" * 35)

                return

    print("Book Not Found!")

def issue_book():
    book_id = input("Enter Book ID to Issue: ")

    updated_lines = []
    found = False

    with open("books.csv", "r") as file:
        header = file.readline()
        updated_lines.append(header)

        for line in file:
            data = line.strip().split(",")

            if data[0] == book_id:
                found = True

                available_copies = int(data[4])

                if available_copies > 0:
                    available_copies -= 1
                    print("Book Issued Successfully!")
                else:
                    print("Book Not Available!")

                line = f"{data[0]},{data[1]},{data[2]},{data[3]},{available_copies},{data[5]}\n"

            updated_lines.append(line)

    with open("books.csv", "w") as file:
        file.writelines(updated_lines)

    if not found:
        print("Book Not Found!")

def return_book():
    book_id = input("Enter Book ID to Return: ")

    late_days = int(input("Days Late: "))
    fine_per_day = int(input("Fine Per Day (₹): "))

    fine = late_days * fine_per_day

    print("Fine Amount: ₹", fine)

    updated_lines = []
    found = False

    with open("books.csv", "r") as file:
        header = file.readline()
        updated_lines.append(header)

        for line in file:
            data = line.strip().split(",")

            if data[0] == book_id:
                found = True

                available_copies = int(data[4])
                total_copies = int(data[5])

                if available_copies < total_copies:
                    available_copies += 1
                    print("Book Returned Successfully!")
                else:
                    print("All copies are already in library!")

                line = f"{data[0]},{data[1]},{data[2]},{data[3]},{available_copies},{total_copies}\n"

            updated_lines.append(line)

    with open("books.csv", "w") as file:
        file.writelines(updated_lines)

    if not found:
        print("Book Not Found!")


def update_book():
    book_id = input("Enter Book ID to Update: ")

    updated_lines = []
    found = False

    with open("books.csv", "r") as file:
        header = file.readline()
        updated_lines.append(header)

        for line in file:
            data = line.strip().split(",")

            if data[0] == book_id:
                found = True

                print("\nEnter New Details")

                book_name = input("New Book Name: ")
                author = input("New Author: ")
                category = input("New Category: ")

                while True:
                    total_copies = int(input("New Total Copies: "))

                    if total_copies >= 0:
                        break

                    print("Copies cannot be negative!")

                available_copies = total_copies

                line = f"{book_id},{book_name},{author},{category},{available_copies},{total_copies}\n"

            updated_lines.append(line)

    with open("books.csv", "w") as file:
        file.writelines(updated_lines)

    if found:
        print("Book Updated Successfully!")
    else:
        print("Book Not Found!")

def delete_book():
    book_id = input("Enter Book ID to Delete: ")
    confirm = input("Are you sure? (Y/N): ")

    if confirm.upper() != "Y":
        print("Deletion Cancelled!")
        return

    remaining_lines = []
    found = False

    with open("books.csv", "r") as file:
        header = file.readline()
        remaining_lines.append(header)

        for line in file:
            data = line.strip().split(",")

            if data[0] != book_id:
                remaining_lines.append(line)
            else:
                found = True

    with open("books.csv", "w") as file:
        file.writelines(remaining_lines)

    if found:
        print("Book Deleted Successfully!")
    else:
        print("Book Not Found!")


while True:
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Search Book By Name")
    print("5. Issue Book")
    print("6. Return Book")
    print("7. Update Book")
    print("8. Delete Book")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        search_book_name()

    elif choice == "5":
        issue_book()

    elif choice == "6":
        return_book()

    elif choice == "7":
        update_book()

    elif choice == "8":
        delete_book()

    elif choice == "9":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")