while True:
    def menu():
        print('---- Калькулятор ----')
        print('1. Сложение')
        print('2. Умножение')
        print('3. Проверка на четность')
        print('4. Выход')
        choice = int(input('Выберите действие(1-4): '))
        if choice == 1:
            print('--- Сложение ---')
            num1 = int(input('Введите число '))
            num2 = int(input('Введите число '))
            otvet = num1 + num2
            print(otvet)

        elif choice == 2:
            print('--- Умножение ---')
            num1 = int(input('Введите число '))
            num2 = int(input('Введите число '))
            otvet = num1 * num2
            print(otvet)

        elif choice == 3:
            print('--- Проверка на четность ---')
            num1 = int(input('Введите число '))
            if num1 // 2:
                otvet = num1 // 2
                print(otvet)
            else:
                print('Ваше число нечетное!')




