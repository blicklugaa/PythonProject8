class BankAccount:
    def __init__(self, money):
        self.money = money

    def show(self):
        print("На рахунку:", self.money, "грн")

    def add_money(self, suma):
        if suma < 0:
            print("Помилка! Не можна поповнювати на від'ємне число")
        else:
            self.money += suma
            print("Рахунок поповнено")

    def withdraw(self, suma):
        if suma == 0:
            print("Помилка! Не можна знімати 0 грн")
            return

        if suma <= self.money:
            self.money -= suma
            print("Гроші знято")
        else:
            print("Недостатньо коштів")
            credit = input("Взяти кредит? (y/n): ")

            if credit == "y":
                borh = suma - self.money
                days = int(input("На скільки днів кредит?: "))

                if days <= 30:
                    pay = borh * 1.03
                else:
                    pay = borh * 1.04

                self.money = 0

                print("Кредит:", borh, "грн")
                print("Потрібно повернути:", round(pay, 2), "грн")
            else:
                print("Операцію скасовано")


acc = BankAccount(1000)

acc.show()
acc.add_money(500)
acc.withdraw(2000)
acc.show()