board = ['_', '1', '2', '3',
              '4', '5', '6',
              '7', '8', '9']
def show_board():
    print()
    print(board[1], board[2], board[3])
    print(board[4], board[5], board[6])
    print(board[7], board[8], board[9])
    print()
def check_winner(p):
    # Строки
    if board[1]==board[2]==board[3]==p: return True
    if board[4]==board[5]==board[6]==p: return True
    if board[7]==board[8]==board[9]==p: return True
    # Столбцы
    if board[1]==board[4]==board[7]==p: return True
    if board[2]==board[5]==board[8]==p: return True
    if board[3]==board[6]==board[9]==p: return True
    # Диагонали
    if board[1]==board[5]==board[9]==p: return True
    if board[3]==board[5]==board[7]==p: return True
    return False

player = 'X'

for step in range(9):
    show_board()
    print(f"Ход игрока {player}")

    move = int(input("Введите номер клетки (1-9): "))

    if board[move] == 'X' or board[move] == 'O':
        print("Клетка занята! Ход пропущен.")
    else:
        board[move] = player

        if check_winner(player):
            show_board()
            print(f"Игрок {player} победил!")
            break

        if player == 'X':
            player = 'O'
        else:
            player = 'X'
else:
    show_board()
    print("Ничья!")
