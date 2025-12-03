import BankAccount

# Пример использования класса
if __name__ == "__main__":
    print("=== Создание счетов ===")
    # Создаем счета с разными начальными балансами
    account1 = BankAccount.BankAccount("Иван Петров", 1000)
    account2 = BankAccount.BankAccount("Анна Сидорова", 500)
    account3 = BankAccount.BankAccount("Олег Иванов")  # Без начального баланса (по умолчанию 0)

    print(account1.get_statement())
    print(account2.get_statement())
    print(account3.get_statement())

    print("\n=== Операции по счетам ===")
    # Депозиты
    print(account1.make_deposit(500))
    print(account2.make_deposit(300))
    print(account3.make_deposit(1000))

    # Снятия
    print(account1.make_withdrawal(200))
    print(account2.make_withdrawal(700))  # Попытка снять больше, чем на счете
    print(account2.make_withdrawal(300))  # Успешное снятие

    # Попытка снять отрицательную сумму
    print(account3.make_withdrawal(-100))

    print("\n=== Текущие балансы ===")
    print(f"{account1.owner}: {account1.get_balance():.2f} руб.")
    print(f"{account2.owner}: {account2.get_balance():.2f} руб.")
    print(f"{account3.owner}: {account3.get_balance():.2f} руб.")

    print("\n=== Использование классового метода calculate_total_balance ===")
    # Создаем список счетов
    accounts_list = [account1, account2, account3]

    # Вычисляем общий баланс с помощью классового метода
    total_balance = BankAccount.BankAccount.calculate_total_balance(accounts_list)
    print(f"Общий баланс всех счетов: {total_balance:.2f} руб.")

    # Проверка с некорректными данными
    print("\n=== Проверка с некорректными данными ===")
    mixed_list = [account1, "не счет", account2, 123]
    total_mixed = BankAccount.BankAccount.calculate_total_balance(mixed_list)
    print(f"Общий баланс (с некорректными данными): {total_mixed:.2f} руб.")

    print("\n=== История операций ===")
    print(account1.get_transaction_history())

    print("\n=== Информация обо всех счетах (через классовый метод) ===")
    print(BankAccount.BankAccount.get_all_accounts_info())

    print("\n=== Дополнительные операции ===")
    # Создаем еще один счет
    account4 = BankAccount.BankAccount("Мария Козлова", 2000)
    print(f"Создан новый счет: {account4.get_statement()}")

    # Обновляем общий баланс
    accounts_list.append(account4)
    new_total = BankAccount.BankAccount.calculate_total_balance(accounts_list)
    print(f"Обновленный общий баланс: {new_total:.2f} руб.")