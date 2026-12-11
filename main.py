from tkinter import Tk, Frame, Label, Button, Text, Menu, END, messagebox
from typing import List


class Robot:
    """Класс учебного исполнителя Робот."""

    SIZE: int = 8

    def __init__(self) -> None:
        """Создает робота и игровое поле."""

        self.row: int = 0
        self.column: int = 0
        self.field: List[List[bool]] = []
        self.create_field()

    def create_field(self) -> None:
        """Создает пустое игровое поле размером 8 на 8."""

        self.field = []

        for i in range(self.SIZE):
            line = []

            for j in range(self.SIZE):
                line.append(False)

            self.field.append(line)

    def place_robot(self, row: int, column: int) -> None:
        """
        Устанавливает начальное положение робота.
        :param row: номер строки
        :param column: номер столбца
        :return: None
        """

        if row < 0 or row >= self.SIZE:
            raise ValueError('Номер строки должен быть от 1 до 8.')

        if column < 0 or column >= self.SIZE:
            raise ValueError('Номер столбца должен быть от 1 до 8.')

        self.row = row
        self.column = column
        self.create_field()

    def move(self, row_change: int, column_change: int) -> None:
        """
        Перемещает робота на одну клетку.
        :param row_change: изменение номера строки
        :param column_change: изменение номера столбца
        :return: None
        """

        new_row = self.row + row_change
        new_column = self.column + column_change

        if not (0 <= new_row < self.SIZE and 0 <= new_column < self.SIZE):
            raise ValueError('Робот уперся в стену! Выполнение программы остановлено.')

        self.row = new_row
        self.column = new_column

    def run_command(self, command: str) -> None:
        """Выполняет одну команду робота."""

        if command == 'ВВЕРХ':
            self.move(-1, 0)
        elif command == 'ВНИЗ':
            self.move(1, 0)
        elif command == 'ВЛЕВО':
            self.move(0, -1)
        elif command == 'ВПРАВО':
            self.move(0, 1)
        elif command == 'ЗАКРАСЬ':
            self.field[self.row][self.column] = True
        else:
            raise ValueError('Неизвестная команда: ' + command)


class RobotApp:
    """Класс графического интерфейса учебного исполнителя Робот."""

    COMMANDS: List[str] = ['ВВЕРХ', 'ВНИЗ', 'ВПРАВО', 'ВЛЕВО', 'ЗАКРАСЬ']

    def __init__(self) -> None:
        """Создает окно программы и все необходимые элементы."""

        self.root: Tk = Tk()
        self.root.title('Учебный исполнитель «Робот»')
        self.root.geometry('1000x570')
        self.root.resizable(False, False)

        self.robot: Robot = Robot()
        self.cells: List[List[Label]] = []

        self.menu()
        self.interface()
        self.change_field()
        self.update_status('Готов к выполнению')

    def menu(self) -> None:
        """Создает меню для выбора начальной строки и столбца."""

        menu_bar = Menu(self.root)
        position_menu = Menu(menu_bar)
        row_menu = Menu(position_menu)
        column_menu = Menu(position_menu)

        for number in range(Robot.SIZE):
            row_menu.add_command(
                label=str(number + 1),
                command=lambda n=number: self.change_place(n, self.robot.column)
            )
            column_menu.add_command(
                label=str(number + 1),
                command=lambda n=number: self.change_place(self.robot.row, n)
            )

        position_menu.add_cascade(label='Строка', menu=row_menu)
        position_menu.add_cascade(label='Столбец', menu=column_menu)
        menu_bar.add_cascade(label='Начальное положение', menu=position_menu)

        self.root.config(menu=menu_bar)

    def interface(self) -> None:
        """Создает игровое поле и панель управления."""

        # Верхняя панель с командами
        buttons_frame = Frame(self.root)
        buttons_frame.pack(pady=20)

        for index, command in enumerate(self.COMMANDS):
            Button(
                buttons_frame,
                text=command,
                width=15,
                height=2,
                font=('Arial', 10, 'bold'),
                command=lambda c=command: self.add_command(c)
            ).grid(row=0, column=index, padx=8)

        # Центральная часть интерфейса
        main_frame = Frame(self.root)
        main_frame.pack(fill='both', expand=True, padx=25, pady=10)
        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_columnconfigure(1, weight=0)
        main_frame.grid_columnconfigure(2, weight=1)

        # Ручной ввод слева
        control_frame = Frame(main_frame)
        control_frame.grid(row=0, column=0, padx=10, sticky='n')

        Label(
            control_frame,
            text='Ручной ввод команд',
            font=('Arial', 13, 'bold')
        ).pack(pady=5)

        Label(
            control_frame,
            text='Введите команды вручную\nили используйте кнопки сверху',
            font=('Arial', 9),
            justify='center'
        ).pack(pady=5)

        self.command_text = Text(
            control_frame,
            width=30,
            height=14,
            font=('Arial', 12)
        )
        self.command_text.pack(pady=5)

        # Игровое поле строго по центру
        board_frame = Frame(main_frame)
        board_frame.grid(row=0, column=1, padx=20)

        self.create_cells(board_frame)

        # Пустой фрейм справа для симметрии (чтобы поле было посередине)
        spacer = Frame(main_frame, width=1)
        spacer.grid(row=0, column=2)

        # Нижняя панель управления
        bottom_frame = Frame(self.root)
        bottom_frame.pack(fill='x', padx=45, pady=20)

        Button(
            bottom_frame,
            text='ПУСК',
            width=20,
            height=2,
            font=('Arial', 12, 'bold'),
            command=self.start_program
        ).pack(side='left')

        Button(
            bottom_frame,
            text='ОЧИСТИТЬ',
            width=20,
            height=2,
            font=('Arial', 12, 'bold'),
            command=self.clear_all
        ).pack(side='right')

        # Строка состояния
        self.status_label = Label(
            self.root,
            text='',
            font=('Arial', 10),
            anchor='w'
        )
        self.status_label.pack(fill='x', padx=25, pady=5)

    def create_cells(self, frame: Frame) -> None:
        """
        Создает клетки игрового поля.
        :param frame: рамка для размещения клеток
        """

        for row in range(Robot.SIZE):
            row_cells: List[Label] = []

            for column in range(Robot.SIZE):
                cell = Label(
                    frame,
                    text='',
                    width=5,
                    height=2,
                    relief='solid',
                    bd=1,
                    bg='white',
                    font=('Arial', 12)
                )

                cell.grid(row=row, column=column, padx=1, pady=1)
                row_cells.append(cell)

            self.cells.append(row_cells)

    def change_place(self, row: int, column: int) -> None:
        """
        Изменяет положение робота через меню.
        :param row: номер строки
        :param column: номер столбца
        """

        try:
            self.robot.place_robot(row, column)
            self.change_field()
            self.update_status('Начальное положение изменено')

        except ValueError as error:
            messagebox.showerror('Ошибка', str(error))

    def add_command(self, command: str) -> None:
        """Добавляет команду в текстовую область."""

        self.command_text.insert(END, command + '\n')

    def check_commands(self, commands: List[str]) -> bool:
        """
        Проверяет правильность введенных команд.
        :param commands: список введенных команд
        :return: True, если все команды правильные, иначе False
        :rtype: bool
        """

        for index, command in enumerate(commands, start=1):
            if command not in self.COMMANDS:
                messagebox.showerror(
                    'Ошибка ввода',
                    f'Неизвестная команда №{index}: {command}'
                )
                return False

        return True

    def change_field(self) -> None:
        """Отображает робота и закрашенные клетки на игровом поле."""

        for row in range(Robot.SIZE):
            for column in range(Robot.SIZE):

                if row == self.robot.row and column == self.robot.column:
                    text = 'Р'
                    color = '#f4b183'

                elif self.robot.field[row][column]:
                    text = ''
                    color = '#90ee90'

                else:
                    text = ''
                    color = 'white'

                self.cells[row][column].config(text=text, bg=color)

    def update_status(self, message: str) -> None:
        """Отображает состояние программы и координаты робота."""

        position = (
            f'Строка: {self.robot.row + 1}, '
            f'столбец: {self.robot.column + 1}'
        )

        self.status_label.config(text=f'{message} | {position}')

    def start_program(self) -> None:
        """Проверяет команды и запускает выполнение алгоритма."""

        command_line = self.command_text.get('1.0', END).strip()

        if not command_line:
            messagebox.showwarning('Нет команд', 'Введите хотя бы одну команду.')
            return

        commands = command_line.upper().split()

        if not self.check_commands(commands):
            return

        for index, command in enumerate(commands, start=1):
            try:
                self.robot.run_command(command)

            except ValueError as error:
                self.change_field()
                self.update_status('Выполнение остановлено')
                messagebox.showerror('Ошибка выполнения', str(error))
                return

            self.change_field()
            self.update_status(f'Выполнена команда {index} из {len(commands)}')
            self.root.update_idletasks()

        self.update_status('Программа выполнена')

    def clear_all(self) -> None:
        """Очищает игровое поле и окно ручного ввода команд."""

        self.robot.create_field()
        self.command_text.delete('1.0', END)

        self.change_field()
        self.update_status('Поле и команды очищены')

    def start(self) -> None:
        """Запускает главный цикл обработки событий окна."""

        self.root.mainloop()


app = RobotApp()
app.start()