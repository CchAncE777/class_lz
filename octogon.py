#Импорт библиотек
import math 
import matplotlib.pyplot as plt
import matplotlib.patches as mp

#Создание класса
class Октагон:
    #Конструктор
    def __init__(self, side):
        self.side = side #Атрибут
        self.k = 1 + math.sqrt(2) #Атрибут
        self.deg = 135 #Атрибут
    
    #метод для нахождения радиуса и площади описанной окружности
    def O_circle(self):
        r = self.side * math.sqrt(self.k / (self.k - 1))
        circle_o = 3.14 * (r ** 2)
        print(f"Радиус описанной окружности: {r}. Площадь описанной окружности: {circle_o}")
        self.r = r

    #метод для нахождения радиуса и площади вписанной окружности
    def V_circle(self):
        R = (self.k / 2) * self.side
        circle_v = 3.14 * (R ** 2)
        print(f"Радиус вписанной окружности: {R}. Площадь вписанной окружности: {circle_v}")
        self.R = R

    #метод для нахождения периметра и площади октагона
    def area_and_perimetr(self):
        per = self.side * 8
        area = 2 * self.k * (self.side ** 2)
        print(f"Периметр октагона: {per}. Площадь октагона: {area}")

    #метод для отрисовки фигур разным цветом
    def function(self):
        fig, ax = plt.subplots()
        R = (self.k / 2) * self.side
        r = self.side * math.sqrt(self.k / (self.k - 1))

        #Задаем фигуры на плоскости с определенным цветом и без внутренней заливки
        Voi_circle = plt.Circle((0, 0), R, color = 'blue', fill = False)
        Ooi_circle = plt.Circle((0, 0), r, color = 'red', fill = False)
        octagon = mp.RegularPolygon((0, 0), 8, radius = r, color = 'black', fill = False)

        #Добавление наших геометрических фигур
        ax.add_patch(Voi_circle)
        ax.add_patch(Ooi_circle)
        ax.add_patch(octagon)
        #Для борьбы с эллипсом(сжатием)
        ax.set_aspect('equal')

        #Задаем нашу плоскость с названием. Показываем ее
        plt.xlim([-1.5 * self.side, 1.5 * self.side])
        plt.ylim([-1.5 * self.side, 1.5 * self.side])
        plt.title('Вписанные и описанные окружности. Октагон')
        plt.show()

    #Деструктор
    def __del__(self):
        print('Удалено')