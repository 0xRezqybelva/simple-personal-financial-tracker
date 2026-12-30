class FinancialTracker:
    def __init__(self):
        self.income = {}
        self.expenses = {}
        self.investment = {}

    def add_income(self, amount, category):
        if category in self.income:
            self.income[category] += amount
        else:
            self.income[category] = amount

    def add_expenses(self, amount, category):
        if category in self.expenses:
            self.expenses[category] += amount
        else:
            self.expenses[category] = amount

    def add_investment(self, amount, investmentProduct):
        net_income = self.get_total_income() - self.get_total_expenses()
        if amount > net_income:
            print(
                "Warning: Your investment exceeds your net income "
                f"(${net_income:.2f}) and was not recorded."
            )
            return False

        if investmentProduct in self.investment:
            self.investment[investmentProduct] += amount
        else:
            self.investment[investmentProduct] = amount
        return True

    def get_total_income(self):
        return sum(self.income.values())

    def get_total_expenses(self):
        return sum(self.expenses.values())

    def get_total_investment(self):
        return sum(self.investment.values())


    def display_summary(self):

        print("=======================================")

        print("Income Summary:")
        for category, amount in self.income.items():
            print("Category:" f"{category}")
            print("Amount:" f"${amount: .2f}")
        print("Total Income ($):", self.get_total_income())

        print("=======================================")

        print("Expenses Summary:")
        for category, amount in self.expenses.items():
            print("Category:" f"{category}")
            print("Amount:" f"${amount: .2f}")
        print("Total Expenses ($):", self.get_total_expenses())

        print("=======================================")

        print("Net Income Summary:")
        net_income = self.get_total_income() - self.get_total_expenses()
        print("Net Income ($):", net_income)

        print("========================================")
        print("Investment Summary:")
        for investmentProduct, amount in self.investment.items():
            print("Investment Product:" f"{investmentProduct}")
            print("Amount:" f"${amount: .2f}")
        print("Total Investment ($):", self.get_total_investment())


print("Python Financial Tracker, please select one function")
print("1. Add Income")
print("2. Add Expenses")
print("3. Add Investment")
print("4. Display Summary")

tracker = FinancialTracker()

while True:
    choice = input("Enter your choice (1-4) or 'q' to quit: ")

    if choice == '1':
        amount = float(input("Enter your income amount:"))
        category = input("Enter the income category:")
        tracker.add_income(amount, category)
    elif choice == '2':
        amount = float(input("Enter your expense amount:"))
        category = input("Enter the expense category:")
        tracker.add_expenses(amount, category)
    elif choice == '3':
        amount = float(input("Enter your investment amount:"))
        investmentProduct = input("Enter the investment product:")
        tracker.add_investment(amount, investmentProduct)
    elif choice == '4':
        tracker.display_summary()
    elif choice == 'q':
        break
    else:
        print("Invalid choice. Please try again.")
