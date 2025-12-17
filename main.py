class ExpenseManager:
    def __init__(self):
        self.people = []
        self.expenses = []

    def add_person(self, name):
        if name not in self.people:
            self.people.append(name)

    def add_expense(self, payer, amount, members):
        split = amount / len(members)
        self.expenses.append({
            "payer": payer,
            "amount": amount,
            "members": members,
            "split": split
        })

    def calculate_balances(self):
        balance = {}
        for person in self.people:
            balance[person] = 0

        for exp in self.expenses:
            payer = exp["payer"]
            amount = exp["amount"]
            split = exp["split"]

            balance[payer] += amount
            for member in exp["members"]:
                balance[member] -= split

        return balance

    def show_result(self):
        balance = self.calculate_balances()
        print("\n------ Final Settlement ------\n")

        debtors = {}
        creditors = {}

        for person in balance:
            if balance[person] < 0:
                debtors[person] = balance[person]
            elif balance[person] > 0:
                creditors[person] = balance[person]

        for debtor in debtors:
            amount_to_pay = abs(debtors[debtor])

            for creditor in creditors:
                if amount_to_pay == 0:
                    break

                if creditors[creditor] > 0:
                    pay = min(amount_to_pay, creditors[creditor])
                    print(f"{debtor} should pay ₹{pay:.2f} to {creditor}")

                    creditors[creditor] -= pay
                    amount_to_pay -= pay



manager = ExpenseManager()
manager.add_person("Arya")
manager.add_person("Riya")
manager.add_person("Aryan")
manager.add_person("Pooja")

manager.add_expense("Arya", 800, ["Arya", "Aryan","Pooja"])
manager.add_expense("Riya", 300, ["Arya", "Riya"])
manager.show_result()
