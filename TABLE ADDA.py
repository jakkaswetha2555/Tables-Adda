print("Welcome to your TABLES ADDA")

while True:
    m = int(input("Enter the number for which you want to print the table: "))
    for j in range(1, 11):
        print(f"{m} x {j} = {m * j}")
    print("Table printed successfully!")
    choice = input("Do you want to print another table? (yes/no): ").strip().lower()
    if choice != 'yes':
        print("Thank you for using TABLES ADDA!")
    break