import matplotlib.pyplot as plt
import pandas as pd

def generate_report(expenses):
    if not expenses:
        print("No data to generate report.")
        return

    df = pd.DataFrame(expenses, columns=['ID', 'Date', 'Category', 'Amount', 'Description'])
    
    # Group by category
    category_summary = df.groupby('Category')['Amount'].sum()
    
    # Plotting
    plt.figure(figsize=(10, 6))
    category_summary.plot(kind='pie', autopct='%1.1f%%', startangle=140)
    plt.title('Spending by Category')
    plt.ylabel('')
    plt.savefig('spending_report.png')
    print("Report saved as 'spending_report.png'")

def list_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    df = pd.DataFrame(expenses, columns=['ID', 'Date', 'Category', 'Amount', 'Description'])
    print("\n--- All Expenses ---")
    print(df.to_string(index=False))
    print("---------------------\n")
