class BankAccount:
    # Классовый атрибут для хранения всех созданных счетов (опционально)
    all_accounts = []

    def __init__(self, owner, balance=0):
        """
        Конструктор класса BankAccount.

        Аргументы:
        owner (str): имя владельца счета
        balance (float): начальный баланс счета (по умолчанию 0)
        """
        self.owner = owner
        self.balance = balance
        self.transaction_history = []  # Дополнительно: история операций
        BankAccount.all_accounts.append(self)  # Добавляем счет в список всех счетов

    def make_deposit(self, amount):
        """
        Вносит деньги на счет.

        Аргументы:
        amount (float): сумма для внесения

        Возвращает:
        str: сообщение об операции
        """
        if amount <= 0:
            return "Ошибка: сумма депозита должна быть положительной"

        self.balance += amount
        self.transaction_history.append(f"Депозит: +{amount:.2f} руб.")
        return f"Внесено {amount:.2f} руб. Новый баланс: {self.balance:.2f} руб."

    def make_withdrawal(self, amount):
        """
        Снимает деньги со счета.

        Аргументы:
        amount (float): сумма для снятия

        Возвращает:
        str: сообщение об операции
        """
        if amount <= 0:
            return "Ошибка: сумма снятия должна быть положительной"

        if amount > self.balance:
            return f"Ошибка: недостаточно средств. Текущий баланс: {self.balance:.2f} руб."

        self.balance -= amount
        self.transaction_history.append(f"Снятие: -{amount:.2f} руб.")
        return f"Снято {amount:.2f} руб. Новый баланс: {self.balance:.2f} руб."

    def get_balance(self):
        """
        Возвращает текущий баланс счета.

        Возвращает:
        float: текущий баланс
        """
        return self.balance

    def get_statement(self):
        """
        Возвращает выписку по счету.

        Возвращает:
        str: информация о владельце и балансе
        """
        return f"Владелец: {self.owner}, Баланс: {self.balance:.2f} руб."

    def get_transaction_history(self):
        """
        Возвращает историю операций по счету.

        Возвращает:
        str: история операций
        """
        if not self.transaction_history:
            return "История операций пуста"

        history = f"История операций для {self.owner}:\n"
        for i, transaction in enumerate(self.transaction_history, 1):
            history += f"{i}. {transaction}\n"
        history += f"Итоговый баланс: {self.balance:.2f} руб."
        return history

    @classmethod
    def calculate_total_balance(cls, accounts):
        """
        Классовый метод для расчета общего баланса всех счетов.

        Аргументы:
        accounts (list): список объектов BankAccount

        Возвращает:
        float: общий баланс всех счетов
        """
        total = 0
        for account in accounts:
            if isinstance(account, cls):
                total += account.get_balance()
            else:
                print(f"Предупреждение: элемент {account} не является объектом BankAccount")
        return total

    @classmethod
    def get_all_accounts_info(cls):
        """
        Дополнительный классовый метод для получения информации обо всех счетах.

        Возвращает:
        str: информация обо всех счетах
        """
        if not cls.all_accounts:
            return "Нет открытых счетов"

        info = "Информация обо всех счетах:\n"
        for account in cls.all_accounts:
            info += f"- {account.get_statement()}\n"
        info += f"Общий баланс всех счетов: {cls.calculate_total_balance(cls.all_accounts):.2f} руб."
        return info
