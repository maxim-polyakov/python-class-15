import Rectangle
# Пример использования класса
if __name__ == "__main__":
    # Создаем прямоугольник с шириной 5 и высотой 3
    rect = Rectangle.Rectangle(5, 3)

    # Вычисляем и выводим площадь
    area = rect.get_area()
    print(f"Площадь прямоугольника: {area}")

    # Вычисляем и выводим периметр
    perimeter = rect.get_perimeter()
    print(f"Периметр прямоугольника: {perimeter}")

    # Пример с другими значениями
    rect2 = Rectangle.Rectangle(7.5, 4.2)
    print(f"\nПлощадь второго прямоугольника: {rect2.get_area()}")
    print(f"Периметр второго прямоугольника: {rect2.get_perimeter()}")