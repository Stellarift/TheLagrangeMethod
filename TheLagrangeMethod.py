import numpy as np

class InterpolationProgram:
    def __init__(self):
        self.x = []
        self.y = []
        self.n = 0
        self.current_x = 0.0
        
    def clear_screen(self):
        """Очистка экрана (кросс-платформенный вариант)"""
        print("\n" * 50)
    
    def print_header(self):
        """Заголовок программы"""
        print("=" * 60)
        print("ПРОГРАММА ДЛЯ ИНТЕРПОЛЯЦИИ ФУНКЦИЙ")
        print("Методы: Лагранжа и Ньютона")
        print("Версия 1.0 | Для учебных целей")
        print("=" * 60)
        print()
    
    def input_data(self):
        """Ввод данных для интерполяции"""
        self.clear_screen()
        self.print_header()
        print("ВВОД ДАННЫХ ДЛЯ ИНТЕРПОЛЯЦИИ")
        print("-" * 40)
        
        #Ввод количества узлов
        while True:
            try:
                n_input = int(input("Введите количество узлов интерполяции (n+1): "))
                if n_input < 2:
                    print("Ошибка: Количество узлов должно быть не менее 2.")
                    continue
                self.n = n_input - 1
                break
            except ValueError:
                print("Ошибка: Неверный ввод. Пожалуйста, введите целое число.")
        
        #Ввод узлов интерполяции
        self.x = []
        self.y = []
        
        print("\nВведите узлы интерполяции (x, y):")
        for i in range(self.n + 1):
            while True:
                try:
                    x_val = float(input(f"x[{i}] = "))
                    y_val = float(input(f"y[{i}] = "))
                    self.x.append(x_val)
                    self.y.append(y_val)
                    break
                except ValueError:
                    print("Ошибка: Неверный ввод. Пожалуйста, введите число.")
        
        #Ввод точки для интерполяции
        while True:
            try:
                self.current_x = float(input(f"\nВведите точку для интерполяции: x* = "))
                break
            except ValueError:
                print("Ошибка: Неверный ввод. Пожалуйста, введите число.")
        
        print("\nДанные успешно введены!")
        input("\nНажмите Enter для продолжения...")
    
    def lagrange_interpolation(self):
        """Интерполяция методом Лагранжа"""
        if not self.x or not self.y:
            print("Ошибка: Сначала введите данные!")
            input("\nНажмите Enter для продолжения...")
            return
        
        self.clear_screen()
        self.print_header()
        print("ИНТЕРПОЛЯЦИЯ ПО ФОРМУЛЕ ЛАГРАНЖА")
        print("-" * 40)
        
        print(f"Вычисление L({self.current_x}):")
        print("L(x) = Σ [y_i * l_i(x)], где l_i(x) = Π (x - x_j)/(x_i - x_j)")
        print()
        
        L = 0.0
        
        for i in range(self.n + 1):
            # Вычисление базисного полинома Лагранжа l_i(x)
            li = 1.0
            li_factors = []
            
            for j in range(self.n + 1):
                if i != j:
                    factor = (self.current_x - self.x[j]) / (self.x[i] - self.x[j])
                    li *= factor
                    li_factors.append(f"({self.current_x:.1f}-{self.x[j]:.1f})/({self.x[i]:.1f}-{self.x[j]:.1f})")
            
            print(f"Слагаемое для i = {i}:")
            print(f"  y[{i}] = {self.y[i]:.4f}")
            print(f"  l_{i}({self.current_x:.1f}) = {' * '.join(li_factors)}")
            print(f"  l_{i}({self.current_x:.1f}) = {li:.5f}")
            
            term = self.y[i] * li
            print(f"  Слагаемое: y[{i}] * l_{i}({self.current_x:.1f}) = {self.y[i]:.4f} * {li:.5f} = {term:.5f}")
            
            L += term
            print(f"  Текущая сумма: {L:.5f}\n")
        
        print("-" * 40)
        print(f"РЕЗУЛЬТАТ: L({self.current_x}) = {L:.6f}")
        print("-" * 40)
        
        input("\nНажмите Enter для возврата в меню...")
        return L
    
    def newton_divided_differences(self):
        """Интерполяция методом Ньютона с разделенными разностями"""
        if not self.x or not self.y:
            print("Ошибка: Сначала введите данные!")
            input("\nНажмите Enter для продолжения...")
            return
        
        self.clear_screen()
        self.print_header()
        print("ИНТЕРПОЛЯЦИЯ ПО ФОРМУЛЕ НЬЮТОНА (разделенные разности)")
        print("-" * 40)
        
        # Создание таблицы разделенных разностей
        n = self.n + 1
        f = np.zeros((n, n))
        
        # Заполнение первого столбца значениями функции
        for i in range(n):
            f[i][0] = self.y[i]
        
        # Вычисление разделенных разностей
        for j in range(1, n):
            for i in range(n - j):
                if abs(self.x[i+j] - self.x[i]) < 1e-10:
                    print("Ошибка: Деление на ноль! Проверьте узлы интерполяции.")
                    return
                f[i][j] = (f[i+1][j-1] - f[i][j-1]) / (self.x[i+j] - self.x[i])
        
        # Вывод таблицы разделенных разностей
        print("Таблица разделенных разностей:")
        print("i    x_i      f[x_i]    f[x_i,x_i+1]  f[x_i,x_i+1,x_i+2]  ...")
        print("-" * 60)
        
        for i in range(n):
            row = f"{i:2d}  {self.x[i]:6.3f}  {f[i][0]:8.3f}"
            for j in range(1, n - i):
                row += f"  {f[i][j]:8.3f}"
            print(row)
        
        print()
        print(f"Вычисление P({self.current_x}):")
        print("P(x) = f[x_0] + f[x_0,x_1]*(x-x_0) + f[x_0,x_1,x_2]*(x-x_0)*(x-x_1) + ...")
        print()
        
        #Вычисление значения полинома Ньютона
        P = f[0][0]
        product = 1.0
        
        print(f"Шаг 1: P = {P:.4f}")
        
        for i in range(1, n):
            product *= (self.current_x - self.x[i-1])
            term = f[0][i] * product
            
            # Формируем выражение для текущего слагаемого
            factors = [f"({self.current_x:.1f}-{self.x[j]:.1f})" for j in range(i)]
            term_expr = f"{f[0][i]:.4f} * {'*'.join(factors)}"
            
            P_prev = P
            P += term
            
            print(f"Шаг {i+1}: P = {P_prev:.4f} + {term_expr} = {P:.4f}")
        
        print("-" * 40)
        print(f"РЕЗУЛЬТАТ: P({self.current_x}) = {P:.6f}")
        print("-" * 40)
        
        input("\nНажмите Enter для возврата в меню...")
        return P
    
    def newton_finite_differences(self):
        """Интерполяция методом Ньютона с конечными разностями"""
        if not self.x or not self.y:
            print("Ошибка: Сначала введите данные!")
            input("\nНажмите Enter для продолжения...")
            return
        
        #Проверка равноотстоящих узлов
        h = self.x[1] - self.x[0]
        for i in range(2, self.n + 1):
            if abs((self.x[i] - self.x[i-1]) - h) > 1e-10:
                print("Ошибка: Узлы не равноотстоящие! Этот метод требует равных шагов.")
                input("\nНажмите Enter для продолжения...")
                return
        
        self.clear_screen()
        self.print_header()
        print("ИНТЕРПОЛЯЦИЯ ПО ФОРМУЛЕ НЬЮТОНА (конечные разности)")
        print("-" * 40)
        
        n = self.n + 1
        d = np.zeros((n, n))
        
        #Заполнение первого столбца значениями функции
        for i in range(n):
            d[i][0] = self.y[i]
        
        #Вычисление конечных разностей
        print("Таблица конечных разностей:")
        print("i    x_i      Δ^0        Δ^1        Δ^2        Δ^3        ...")
        print("-" * 60)
        
        #Выводим первую строку (нулевые разности)
        row = f"{0:2d}  {self.x[0]:6.3f}  {d[0][0]:8.3f}"
        for j in range(1, n):
            row += " " * 10  # Заполнитель для отсутствующих разностей
        print(row)
        
        #Вычисляем и выводим остальные строки
        for i in range(1, n):
            row = f"{i:2d}  {self.x[i]:6.3f}  {d[i][0]:8.3f}"
            for j in range(1, i+1):
                d[i-j][j] = d[i-j+1][j-1] - d[i-j][j-1]
                row += f"  {d[i-j][j]:8.3f}"
            
            #Дополняем строку пробелами для выравнивания
            for j in range(i+1, n):
                row += " " * 10
            print(row)
        
        print()
        
        #Вычисление коэффициентов полинома Ньютона
        a = [0.0] * n
        a[0] = d[0][0]
        
        for i in range(1, n):
            a[i] = d[0][i]
            for j in range(1, i+1):
                a[i] = a[i] / j
        
        #Вывод коэффициентов
        print("Коэффициенты полинома Ньютона:")
        for i in range(n):
            print(f"a[{i}] = {a[i]:.6f}")
        print()
        
        #Вычисление значения полинома
        t = (self.current_x - self.x[0]) / h
        P = a[0]
        
        print(f"Вычисление P({self.current_x}):")
        print(f"h = {h:.3f}, t = (x - x₀)/h = ({self.current_x:.3f} - {self.x[0]:.3f})/{h:.3f} = {t:.3f}")
        print(f"P = a[0] = {P:.4f}")
        print()
        
        for i in range(1, n):
            L = a[i]
            for j in range(1, i+1):
                L *= (t - j + 1)
            
            P_prev = P
            P += L
            
            #Формируем выражение для слагаемого
            factors = [f"(t-{j-1})" for j in range(1, i+1)]
            term_expr = f"{a[i]:.4f}"
            if factors:
                term_expr += f"*{'*'.join(factors)}"
            
            print(f"Шаг {i}: P = {P_prev:.4f} + {term_expr} = {P:.4f}")
        
        print("-" * 40)
        print(f"РЕЗУЛЬТАТ: P({self.current_x}) = {P:.6f}")
        print("-" * 40)
        
        input("\nНажмите Enter для возврата в меню...")
        return P
    
    def show_data(self):
        """Показать введенные данные"""
        self.clear_screen()
        self.print_header()
        print("ТЕКУЩИЕ ДАННЫЕ")
        print("-" * 40)
        
        if not self.x or not self.y:
            print("Данные не введены.")
        else:
            print(f"Количество узлов: {self.n + 1}")
            print(f"Точка для интерполяции: x* = {self.current_x}")
            print("\nУзлы интерполяции:")
            print("i     x[i]     y[i]")
            print("-" * 20)
            for i in range(self.n + 1):
                print(f"{i:2d}  {self.x[i]:8.3f}  {self.y[i]:8.3f}")
        
        print()
        input("\nНажмите Enter для возврата в меню...")
    
    def test_example(self):
        """Тестовый пример"""
        self.clear_screen()
        self.print_header()
        print("ТЕСТОВЫЙ ПРИМЕР")
        print("-" * 40)
        
        #Устанавливаем тестовые данные
        self.n = 4  # 5 узлов
        self.x = [1.0, 2.0, 3.0, 4.0, 5.0]
        self.y = [1.0, 4.0, 9.0, 16.0, 25.0]  # y = x^2
        self.current_x = 2.5
        
        print("Функция: y = x²")
        print("Узлы интерполяции:")
        for i in range(self.n + 1):
            print(f"  x[{i}] = {self.x[i]:.1f}, y[{i}] = {self.y[i]:.1f}")
        
        exact_value = self.current_x ** 2
        print(f"\nТочка для интерполяции: x* = {self.current_x}")
        print(f"Точное значение: y({self.current_x}) = {exact_value:.2f}")
        
        print("\nВыберите метод для проверки:")
        print("1. Метод Лагранжа")
        print("2. Метод Ньютона (разделенные разности)")
        print("3. Метод Ньютона (конечные разности)")
        print("4. Сравнить все методы")
        print("0. Назад в меню")
        
        choice = input("\nВыберите действие (0-4): ")
        
        if choice == '1':
            result = self.lagrange_interpolation_simple()
            print(f"\nОтклонение от точного значения: {abs(result - exact_value):.6f}")
            input("\nНажмите Enter для продолжения...")
        elif choice == '2':
            result = self.newton_divided_simple()
            print(f"\nОтклонение от точного значения: {abs(result - exact_value):.6f}")
            input("\nНажмите Enter для продолжения...")
        elif choice == '3':
            result = self.newton_finite_simple()
            print(f"\nОтклонение от точного значения: {abs(result - exact_value):.6f}")
            input("\nНажмите Enter для продолжения...")
        elif choice == '4':
            self.compare_methods()
        else:
            return
    
    def compare_methods(self):
        """Сравнение результатов разных методов"""
        self.clear_screen()
        self.print_header()
        print("СРАВНЕНИЕ РЕЗУЛЬТАТОВ")
        print("-" * 40)
        
        if not self.x or not self.y:
            print("Ошибка: Нет данных для сравнения!")
            input("\nНажмите Enter для продолжения...")
            return
        
        #Вычисляем всеми методами
        print("Вычисление методом Лагранжа...")
        result_lagrange = self.lagrange_interpolation_simple()
        
        print("Вычисление методом Ньютона (разделенные разности)...")
        result_newton_divided = self.newton_divided_simple()
        
        print("Вычисление методом Ньютона (конечные разности)...")
        result_newton_finite = self.newton_finite_simple()
        
        self.clear_screen()
        self.print_header()
        print("СРАВНЕНИЕ РЕЗУЛЬТАТОВ")
        print("-" * 40)
        
        print(f"Метод Лагранжа:          {result_lagrange:.6f}")
        print(f"Метод Ньютона (разд.р.): {result_newton_divided:.6f}")
        print(f"Метод Ньютона (кон.р.):  {result_newton_finite:.6f}")
        print()
        
        #Находим максимальную разницу
        results = [result_lagrange, result_newton_divided, result_newton_finite]
        max_diff = max(results) - min(results)
        
        print(f"Максимальная разница:    {max_diff:.10f}")
        
        if max(results) > 0:
            rel_error = (max_diff / max(results)) * 100
            print(f"Относительная погрешность: {rel_error:.4f}%")
        
        print()
        input("\nНажмите Enter для продолжения...")
    
    def lagrange_interpolation_simple(self):
        """Упрощенный метод Лагранжа (без вывода шагов)"""
        L = 0.0
        for i in range(self.n + 1):
            li = 1.0
            for j in range(self.n + 1):
                if i != j:
                    li *= (self.current_x - self.x[j]) / (self.x[i] - self.x[j])
            L += self.y[i] * li
        return L
    
    def newton_divided_simple(self):
        """Упрощенный метод Ньютона с разделенными разностями"""
        n = self.n + 1
        f = np.zeros((n, n))
        
        for i in range(n):
            f[i][0] = self.y[i]
        
        for j in range(1, n):
            for i in range(n - j):
                f[i][j] = (f[i+1][j-1] - f[i][j-1]) / (self.x[i+j] - self.x[i])
        
        P = f[0][0]
        product = 1.0
        
        for i in range(1, n):
            product *= (self.current_x - self.x[i-1])
            P += f[0][i] * product
        
        return P
    
    def newton_finite_simple(self):
        """Упрощенный метод Ньютона с конечными разностями"""
        n = self.n + 1
        d = np.zeros((n, n))
        
        for i in range(n):
            d[i][0] = self.y[i]
        
        for i in range(1, n):
            for j in range(1, i+1):
                d[i-j][j] = d[i-j+1][j-1] - d[i-j][j-1]
        
        #Проверка равноотстоящих узлов
        h = self.x[1] - self.x[0]
        
        #Вычисление коэффициентов
        a = [0.0] * n
        a[0] = d[0][0]
        
        for i in range(1, n):
            a[i] = d[0][i]
            for j in range(1, i+1):
                a[i] = a[i] / j
        
        #Вычисление значения
        t = (self.current_x - self.x[0]) / h
        P = a[0]
        
        for i in range(1, n):
            L = a[i]
            for j in range(1, i+1):
                L *= (t - j + 1)
            P += L
        
        return P
    
    def show_navigation(self):
        """Показать структуру навигации"""
        self.clear_screen()
        self.print_header()
        print("СТРУКТУРА МЕНЮ НАВИГАЦИИ")
        print("-" * 40)
        print("""
Выберите действие:
1 → Ввод данных → Главное меню → 1 → Метод Лагранжа → Результат → Главное меню
2 → Ввод данных → Главное меню → 2 → Метод Ньютона → Результат → Главное меню
3 → Ввод данных → Главное меню → 3 → Метод Ньютона (кон.разн.) → Результат → Главное меню
4 → Показать текущие данные → Главное меню
5 → Очистить + Новый ввод данных → Главное меню
6 → Автоматический тест → Главное меню
7 → Завершение программы
        """)
        input("\nНажмите Enter для возврата в меню...")
    
    def main_menu(self):
        """Главное меню программы"""
        while True:
            self.clear_screen()
            self.print_header()
            print("ГЛАВНОЕ МЕНЮ")
            print("-" * 40)
            print("1. Интерполяция методом Лагранжа")
            print("2. Интерполяция методом Ньютона (разделенные разности)")
            print("3. Интерполяция методом Ньютона (конечные разности)")
            print("4. Показать введенные данные")
            print("5. Ввести новые данные")
            print("6. Тестовый пример")
            print("7. Структура навигации")
            print("8. Сравнить методы")
            print("9. Выход")
            print()
            
            choice = input("Выберите действие (1-9): ")
            
            if choice == '1':
                self.lagrange_interpolation()
            elif choice == '2':
                self.newton_divided_differences()
            elif choice == '3':
                self.newton_finite_differences()
            elif choice == '4':
                self.show_data()
            elif choice == '5':
                self.input_data()
            elif choice == '6':
                self.test_example()
            elif choice == '7':
                self.show_navigation()
            elif choice == '8':
                self.compare_methods()
            elif choice == '9':
                self.clear_screen()
                print("\n" * 3)
                print(" " * 20 + "=" * 30)
                print(" " * 20 + "Программа завершена.")
                print(" " * 20 + "Спасибо за использование!")
                print(" " * 20 + "=" * 30)
                print("\n" * 3)
                break
            else:
                print("Неверный выбор! Пожалуйста, выберите от 1 до 9.")
                input("\nНажмите Enter для продолжения...")

def main():
    """Основная функция программы"""
    program = InterpolationProgram()
    program.main_menu()

if __name__ == "__main__":
    main()