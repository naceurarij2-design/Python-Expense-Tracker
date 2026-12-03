expenses = []

def add_expense():
    description = input("Description : ")
    amount = float(input("Montant : "))
    
    expenses.append({
        "description": description,
        "amount": amount
    })
    
    print("Depense ajoutee !")


def show_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    average = sum(expense["amount"] for expense in expenses) / len(expenses)
    print(f"Average expense: {average:.2f}")
    


def show_total():
    if not expenses:
        print("No expenses recorded.")
        return

    total = sum(expense["amount"] for expense in expenses)
    print(f"Total : {total:.2f}")





def main():
  while True:
   print("\n===== PERSONAL BUDGET MANAGER =====")

   print("1. Add an expense")
   print("2. View expenses")
   print("3. Show total")
   print("4. Exit")
   print("5. Delete an expense")
   print("6. Show average")
   choice = input("Choose an option: ")
   if choice == "1":
    add_expense()
   elif choice == "2":
    show_expenses()
   elif choice == "3":
    show_total()
   elif choice == "4":
    print("Goodbye!")
    break
   elif choice == "5":
    delete_expense()
   elif choice == "6":
    show_average()
   else:
    print("Invalid option.")
if __name__ == "__main__":
  main()