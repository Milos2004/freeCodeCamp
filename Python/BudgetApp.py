class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []
    def deposit(self, amount, description=''):
        self.ledger.append({
            'amount': amount,
            'description': description
        })
    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            self.ledger.append({
                'amount': -amount,
                'description': description
            })
            return True
        else:
            return False
    def get_balance(self):
        balance = 0
        for item in self.ledger:
            balance += item['amount']
        return balance
    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {category.name}')
            category.deposit(amount, f'Transfer from {self.name}')
            return True
        else:
            return False
    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        return True
    def __str__(self):
        output = f'*************{self.name}*************\n'
        for item in self.ledger:
            description = item['description'][:23]
            amount = item['amount']
            output += f'{description:<23}{amount:>7.2f}\n'
        output += f'Total: {self.get_balance()}'
        return output
def create_spend_chart(categories):
    output = 'Percentage spent by category\n'
    total_spent = 0
    categories_spent = []
    max_len = -1
    for category in categories:
        if len(category.name) > max_len:
            max_len = len(category.name)
        for item in category.ledger:
            amount = item['amount']
            if amount < 0:
                total_spent += abs(amount)
    for category in categories:
        category_spent = 0
        for item in category.ledger:
            amount = item['amount']
            if amount < 0:
                category_spent += abs(amount)
        percentage = (category_spent / total_spent * 100) // 10 * 10
        categories_spent.append(percentage)  
    x = 100
    while x >= 0:
        output += f'{x:>3}|'
        for category_spent in categories_spent:
            if category_spent >= x:
                output += ' o '
            else:
                output += '   '
        output += ' \n'
        x -= 10
    output += '    ' + ('-' * (3 * len(categories))) + '-\n'
    for i in range(max_len):
        output += '     '
        for category in categories:
            if i < len(category.name):
                output += category.name[i] + '  '
            else:
                output += '   '
        if i < max_len - 1:
            output += '\n'
    
    return output

food = Category("Food")
food.deposit(1000, "deposit")
food.withdraw(500.00, "groceries")

clothing = Category("Clothing")
clothing.deposit(1000, "deposit")
clothing.withdraw(100.00, "buying new clothes")

auto = Category("Auto")
auto.deposit(1000, "deposit")
auto.withdraw(200.00, "fuel")

food.transfer(200, clothing)


categories = [food, clothing, auto]
chart_str = create_spend_chart(categories)

print(clothing)
print(chart_str)
