
from tabulate import tabulate

# Student database
students = [
    [1, "Rahul", 21, "Bangalore"],
    [2, "Priya", 22, "Mumbai"],
    [3, "Amit", 23, "Delhi"]
]

headers = ["ID", "Name", "Age", "City"]


# Get all student records
def get_students():
    return students


# Generate formatted student table
def display_students(data):
    return tabulate(data, headers=headers, tablefmt="grid")


# Main function
def main():
    print(display_students(get_students()))


if __name__ == "__main__":
    main()
