print("Welcome to SmartSpend")

income = float(input("Enter your monthly income: "))
total = 0
# NEW
expenses = []

while True:
    amount = float(input("Enter expense (0 to stop): "))

    if amount == 0:
        break

    total = total + amount
    # NEW
    category = input("Category (food, rent...): ")
    expenses.append([category, amount])

balance = income - total

# NEW
for item in expenses:
    print(item[0], item[1])

print("Total expenses:", total)
print("Remaining balance:", balance)

if balance < 0:
    print("Warning: you are overspending!")
else:
    print("Good job! You are saving money.")

with open("expenses.txt", "a") as file:
    for item in expenses:
        file.write(item[0] + " " + str(item[1]) + "\n")

print("Expenses saved!")   