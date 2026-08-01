from database import Database
from analytics import generate_report, list_expenses

def main():
    db = Database()
    
    while True:
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Generate Visual Report")
        print("4. Delete Expense")
        print("5. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == '1':
            category = input("Category (e.g., Food, Rent, Fun): ")
            try:
                amount = float(input("Amount: "))
                desc = input("Description: ")
                db.add_expense(category, amount, desc)
                print("Expense added successfully!")
            except ValueError:
                print("Invalid amount. Please enter a number.")
        
        elif choice == '2':
            expenses = db.get_all_expenses()
            list_expenses(expenses)
            
        elif choice == '3':
            expenses = db.get_all_expenses()
            generate_report(expenses)
            
        elif choice == '4':
            try:
                exp_id = int(input("Enter Expense ID to delete: "))
                db.delete_expense(exp_id)
                print(f"Expense {exp_id} deleted.")
            except ValueError:
                print("Invalid ID.")
                
        elif choice == '5':
            db.close()
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
