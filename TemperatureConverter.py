class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        """
        Преобразует температуру из градусов Цельсия в градусы Фаренгейта.

        Формула: F = C × 9/5 + 32

        Аргументы:
        celsius (float): температура в градусах Цельсия

        Возвращает:
        float: температура в градусах Фаренгейта
        """
        return celsius * 9 / 5 + 32

    @staticmethod
    def fahrenheit_to_celsius(fahrenheit):
        """
        Преобразует температуру из градусов Фаренгейта в градусы Цельсия.

        Формула: C = (F - 32) × 5/9

        Аргументы:
        fahrenheit (float): температура в градусах Фаренгейта

        Возвращает:
        float: температура в градусах Цельсия
        """
        return (fahrenheit - 32) * 5 / 9

    @staticmethod
    def get_conversion_formulas():
        """
        Возвращает строку с формулами преобразования температур.
        Это дополнительный метод для демонстрации.

        Возвращает:
        str: строку с формулами преобразования
        """
        return "Формулы:\nC → F: F = C × 9/5 + 32\nF → C: C = (F - 32) × 5/9"