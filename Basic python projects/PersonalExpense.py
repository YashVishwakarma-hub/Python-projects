expense = []

def add_expense(amount, category):
    amount = float(input("Enter the amount of expense: ")) ;
    category = input("Enter category (food/household/shopping/other): ");
    expense.append({"amount": amount, "category": category});
    print("Expense added successfully. \n");
    
def show_expenses():
        if not expense:
            print("No expenses recorded.");
            
        else:
            for expenses in expense:
                print(f"Amount: {expenses['amount']} - Category: {expenses['category']} \n");
                
def total_expense():
    total = sum(expenses["amount"] for expenses in expense)
    print(f"Total expenses: ${total} \n");   
    
print("=== Personal Expense Tracker === \n");

while True:
    print("1. Add Expense" );
    print("2. Show Expenses");
    print("3. Total Expenses");
    print("4. Exit");
    
    choice = input("Choose an option (1-4): ");

    if choice == "1":
        add_expense("amount", "category");
    
    elif choice == "2":
        show_expenses()
    
    elif choice == "3":
        total_expense()
    
    elif choice == "4":
        print("Goodbye!")
        
    else:
        print("Invalid choice. Try again.")