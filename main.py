"""
Итоговый проект: Крестики-нолики 3x3.
Два игрока поочерёдно вводят координаты клетки.
Победа: три одинаковых символа в строке, столбце или диагонали.
Ничья: все клетки заполнены, победителя нет.
"""

# Игровое поле — список из 9 строк (индексы 0..8)
EMPTY = " "          # пустая клетка
X = "X"              # первый игрок
O = "O"              # второй игрок
WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # строки
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # столбцы
    (0, 4, 8), (2, 4, 6),              # диагонали
]


def create_board() -> list[str]:
    """Создаёт пустое поле 3x3 (9 клеток)."""
    return [EMPTY] * 9


def display_board(board: list[str]) -> None:
    """Отображает игровое поле с номерами клеток."""
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def check_winner(board: list[str], player: str) -> bool:
    """
    Проверяет, есть ли у игрока три символа в линию
    (строка, столбец или диагональ).
    """
    return any(all(board[i] == player for i in line) for line in WIN_LINES)


def check_draw(board: list[str]) -> bool:
    """Проверяет ничью: поле заполнено полностью, пустых клеток нет."""
    return all(cell != EMPTY for cell in board)


def get_move(board: list[str], player: str) -> int:
    """
    Запрашивает у игрока ход и проверяет корректность ввода.
    Возвращает индекс клетки (0..8).
    """
    while True:
        raw = input(f"Игрок {player}, введите номер клетки (1-9): ").strip()

        # 1. Введено число?
        if not raw.isdigit():
            print("[ERROR] Нужно ввести число от 1 до 9.")
            continue

        cell = int(raw)

        # 2. Число в диапазоне?
        if not (1 <= cell <= 9):
            print("[ERROR] Клетка должна быть от 1 до 9.")
            continue

        index = cell - 1  # переводим в индекс 0..8

        # 3. Клетка свободна?
        if board[index] != EMPTY:
            print(f"[ERROR] Клетка {cell} уже занята символом '{board[index]}'.")
            continue

        return index


def play_game() -> None:
    """Основной игровой цикл."""
    board = create_board()
    current = X  # первый ход делает X

    print("=" * 30)
    print("   КРЕСТИКИ-НОЛИКИ 3x3")
    print("=" * 30)
    print("Игроки ходят по очереди: X и O.")
    print("Клетки пронумерованы от 1 до 9 (слева направо, сверху вниз).")

    display_board(board)

    while True:
        move = get_move(board, current)
        board[move] = current

        print(f"[LOG] Игрок {current} занял клетку {move + 1}")
        display_board(board)

        # Проверка победы
        if check_winner(board, current):
            print(f"ПОБЕДА! Игрок {current} собрал три в ряд!")
            break

        # Проверка ничьей
        if check_draw(board):
            print("НИЧЬЯ! Поле заполнено, победителя нет.")
            break

        # Передаём ход второму игроку
        current = O if current == X else X


def main() -> None:
    """Запускает игру и спрашивает, играть ли ещё раз."""
    while True:
        play_game()

        while True:
            again = input("Сыграть ещё раз? (да/нет): ").strip().lower()
            if again in ("да", "нет"):
                break
            print("Пожалуйста, введите 'да' или 'нет'.")

        if again == "нет":
            print("Спасибо за игру! До встречи!")
            break


if __name__ == "__main__":
    main()

