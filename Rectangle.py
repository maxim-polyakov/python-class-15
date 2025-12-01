class Rectangle:
    width = None
    height = None
    def __init__(self, width, height):
        """
        Конструктор класса Rectangle.

        Аргументы:
        width (float): ширина прямоугольника
        height (float): высота прямоугольника
        """
        Rectangle.width = width
        Rectangle.height = height

    @classmethod
    def get_area(cls):
        """
        Вычисляет площадь прямоугольника.

        Возвращает:
        float: площадь прямоугольника (width * height)
        """
        return cls.width * cls.height

    @classmethod
    def get_perimeter(cls):
        """
        Вычисляет периметр прямоугольника.

        Возвращает:
        float: периметр прямоугольника (2 * (width + height))
        """
        return 2 * (cls.width + cls.height)