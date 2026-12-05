from tkinter import Tk, Frame, Label, Button, Text, Menu, END, messagebox
from typing import List


class Robot:
    """Класс учебного исполнителя Робот."""

    SIZE: int = 8

    def __init__(self) -> None:
        """
        Создает робота и игровое поле.
        Начальное положение робота — первая клетка поля.
        """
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

    def set_position(self, row: int, column: int) -> None:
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

        if new_row < 0 or new_row >= self.SIZE:
            raise ValueError(
                'Робот уперся в стену! Выполнение программы остановлено.'
            )
        if new_column < 0 or new_column >= self.SIZE:
            raise ValueError(
                'Робот уперся в стену! Выполнение программы остановлено.'
            )
        self.row = new_row
        self.column = new_column

    def execute(self, command: str) -> None:
        """
        Выполняет одну команду робота.

        :param command: название команды
        :return: None
        """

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

    COMMANDS: List[str] = ['ВВЕРХ','ВНИЗ','ВПРАВО','ВЛЕВО','ЗАКРАСЬ']

    def __init__(self) -> None:
        """Создает окно программы и все необходимые элементы."""

        self.root: Tk = Tk()
        self.root.title('Учебный исполнитель «Робот»')
        self.root.geometry('800x560')
        self.root.resizable(False, False)
        self.robot: Robot = Robot()
        self.cells: List[List[Label]] = []
        self.command_text: Text
        self.status_label: Label
        self.create_menu()
        self.create_interface()
        self.draw_field()

        self.update_status('Готов к выполнению')

    def create_menu(self) -> None:
        """Создает меню для выбора начальной строки и столбца."""

        menu_bar = Menu(self.root)
        position_menu = Menu(menu_bar, tearoff=0)
        row_menu = Menu(position_menu, tearoff=0)
        column_menu = Menu(position_menu, tearoff=0)

        for number in range(Robot.SIZE):
            row_menu.add_command(
                label=str(number + 1),
                command=lambda n=number: self.change_position(
                    n, self.robot.column
                )
            )
            column_menu.add_command(
                label=str(number + 1),
                command=lambda n=number: self.change_position(
                    self.robot.row, n
                )
            )
        position_menu.add_cascade(
            label='Строка',
            menu=row_menu
        )
        position_menu.add_cascade(
            label='Столбец',
            menu=column_menu
        )
        menu_bar.add_cascade(
            label='Начальное положение',
            menu=position_menu
        )
        self.root.config(menu=menu_bar)

    def create_interface(self) -> None:
        """Создает игровое поле и панель управления."""

        main_frame = Frame(self.root)
        main_frame.pack(padx=15, pady=15)
        board_frame = Frame(main_frame)
        board_frame.grid(row=0, column=0, padx=15, pady=5)
        self.create_cells(board_frame)
        control_frame = Frame(main_frame)
        control_frame.grid(row=0,column=1,padx=15,pady=5,sticky='n')
        Label(control_frame,text='Команды',font=('Arial', 14, 'bold')).pack(pady=5)
        buttons_frame = Frame(control_frame)
        buttons_frame.pack(pady=5)
        for index, command in enumerate(self.COMMANDS):

            Button(buttons_frame,text=command,width=12,command=lambda c=command: self.add_command(c)).grid(
                row=index // 2,
                column=index % 2,
                padx=3,
                pady=3,
                sticky='ew'
            )

        Label(
            control_frame,
            text='Введите команды вручную или используйте кнопки\n',
            wraplength=430,
            justify='center'
        ).pack(pady=5)

        self.command_text = Text(control_frame,width=31,height=14,font=('Arial', 11))
        self.command_text.pack(pady=5)
        Button(control_frame,text='ПУСК',width=20,height=2,font=('Arial', 12, 'bold'),command=self.start_program).pack(pady=10)
        self.status_label = Label(self.root,text='',font=('Arial', 10),anchor='w')
        self.status_label.pack(fill='x',padx=20,pady=5)

    def create_cells(self, frame: Frame) -> None:
        """Создает клетки игрового поля."""

        for row in range(Robot.SIZE):
            row_cells: List[Label] = []
            for column in range(Robot.SIZE):
                cell = Label(frame,text='',width=5,height=2,relief='solid',bd=1,bg='white',font=('Arial', 12))
                cell.grid(row=row,column=column,padx=1,pady=1)
                row_cells.append(cell)
            self.cells.append(row_cells)

    def change_position(self, row: int, column: int) -> None:
        """
        Изменяет положение робота через меню.

        :param row: новая строка
        :param column: новый столбец
        :return: None
        """

        try:
            self.robot.set_position(row, column)
            self.draw_field()
            self.update_status('Начальное положение изменено')

        except ValueError as error:
            messagebox.showerror('Ошибка', str(error))

    def add_command(self, command: str) -> None:
        """
        Добавляет команду в текстовую область.

        :param command: название команды
        :return: None
        """

        self.command_text.insert(END, command + '\n')

    def draw_field(self) -> None:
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

                self.cells[row][column].config(text=text,bg=color)

    def update_status(self, message: str) -> None:
        """
        Отображает состояние программы и координаты робота.

        :param message: сообщение о состоянии программы
        :return: None
        """

        position = 'Строка: {}, столбец: {}'.format(self.robot.row + 1, self.robot.column + 1)
        self.status_label.config(text=message + ' | ' + position)

    def check_commands(self, commands: List[str]) -> bool:
        """
        Проверяет правильность введенных команд.

        :param commands: список команд
        :return: True, если все команды правильные, иначе False
        """

        for index, command in enumerate(commands, start=1):
            if command not in self.COMMANDS:
                messagebox.showerror('Ошибка ввода','Неизвестная команда №{}: {}'.format(index, command))
                return False
        return True

    def start_program(self) -> None:
        """Проверяет команды и запускает выполнение алгоритма."""

        command_line = self.command_text.get('1.0', END).strip()
        if not command_line:
            messagebox.showwarning('Нет команд', 'Введите хотя бы одну команду.')
            return

        commands = command_line.upper().split()
        if not self.check_commands(commands):
            return
        self.command_text.delete('1.0', END)

        for index, command in enumerate(commands, start=1):
            try:
                self.robot.execute(command)
            except ValueError as error:
                self.draw_field()
                self.update_status('Выполнение остановлено')
                messagebox.showerror('Ошибка выполнения', str(error))
                return

            self.draw_field()
            self.update_status('Выполнена команда {} из {}'.format(index, len(commands)))
            self.root.update_idletasks()

        self.update_status('Программа выполнена')

    def run(self) -> None:
        """Запускает главный цикл обработки событий окна."""

        self.root.mainloop()


def main() -> None:
    """Создает объект приложения и запускает программу."""

    app = RobotApp()
    app.run()


if __name__ == '__main__':
    main()
