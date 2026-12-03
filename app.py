from tabulate import tabulate

data = [
    [1, "Rahul", 21, "Bangalore"],
    [2, "Priya", 22, "Mumbai"],
    [3, "Amit", 23, "Delhi"]
]

headers = ["ID", "Name", "Age", "City"]

print(tabulate(data, headers=headers, tablefmt="grid"))
@app.route('/about')
def about():
    return 'Welcome to the About Page!'