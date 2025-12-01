import TemperatureConverter

# Пример использования класса
if __name__ == "__main__":
    # Пример 1: Преобразование из Цельсия в Фаренгейт
    print("=== Преобразование из Цельсия в Фаренгейт ===")
    test_temps_c = [0, 20, 37, 100, -40]

    for temp_c in test_temps_c:
        temp_f = TemperatureConverter.TemperatureConverter.celsius_to_fahrenheit(temp_c)
        print(f"{temp_c}°C = {temp_f:.1f}°F")

    # Пример 2: Преобразование из Фаренгейта в Цельсий
    print("\n=== Преобразование из Фаренгейта в Цельсий ===")
    test_temps_f = [32, 68, 98.6, 212, -40]

    for temp_f in test_temps_f:
        temp_c = TemperatureConverter.TemperatureConverter.fahrenheit_to_celsius(temp_f)
        print(f"{temp_f}°F = {temp_c:.1f}°C")

    # Пример 3: Демонстрация симметричности преобразований
    print("\n=== Проверка симметричности преобразований ===")
    original_c = 25
    converted_f = TemperatureConverter.TemperatureConverter.celsius_to_fahrenheit(original_c)
    converted_back_c = TemperatureConverter.TemperatureConverter.fahrenheit_to_celsius(converted_f)

    print(f"Исходная температура: {original_c}°C")
    print(f"Преобразованная в Фаренгейт: {converted_f:.1f}°F")
    print(f"Обратное преобразование в Цельсий: {converted_back_c:.1f}°C")

    # Пример 4: Вывод формул
    print(f"\n{TemperatureConverter.TemperatureConverter.get_conversion_formulas()}")

    # Пример 5: Использование без создания экземпляра класса
    print("\n=== Использование напрямую из класса ===")
    # Обратите внимание: мы не создаем объект TemperatureConverter()
    human_temp_c = 36.6
    human_temp_f = TemperatureConverter.TemperatureConverter.celsius_to_fahrenheit(human_temp_c)
    print(f"Нормальная температура тела: {human_temp_c}°C = {human_temp_f:.1f}°F")

    room_temp_f = 70
    room_temp_c = TemperatureConverter.TemperatureConverter.fahrenheit_to_celsius(room_temp_f)
    print(f"Комнатная температура: {room_temp_f}°F = {room_temp_c:.1f}°C")