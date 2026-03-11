#tic tac toe
# by gilad zer

import random

def main_loop(board, is_vs_computer, player_1_name, player_2_name, player_1_symbol, player_2_symbol):
    current_player = player_1_symbol
    while True:
        game_table(board)
        if current_player == player_1_symbol:
            player_name = player_1_name
        else:
            player_name = player_2_name

        if is_vs_computer and current_player != player_1_symbol:
            print("Computer move:")
            vs_computer(board, current_player)
        else:
            player_turn(board, current_player, player_name)

        if winner(board) != None:
            print(f"the winner is {player_name} - {current_player}. congratulations! :)")
            game_table(board)
            break
        if tie(board):
            print("its a tie!")
            game_table(board)
            break

        if current_player == player_1_symbol:
            current_player = player_2_symbol
        else:
            current_player = player_1_symbol

def game_table(board_mtrx):
    for x, row in enumerate(board_mtrx):
        for i, unit in enumerate(row):
            print(unit, end=" ")
            if i < len(row) - 1:
                print("|", end=" ")
        print()
        if x < len(board_mtrx)-1:
            print("-" * len(row) * 3)

def vs_computer(board, current_player):
    while True:
        max_places = len(board) * len(board[0])
        computer_play = random.randint(1, max_places)
        if enter_mtrx(board, computer_play, current_player):
            break

def valid_input(board_mtrx, player_name):
    max_places = len(board_mtrx) * len(board_mtrx[0])
    while True:
        try:
            move = int(input(f"{player_name}, do your move! (1 - {max_places}) "))
        except ValueError:
            print("please enter a number")
            continue
        if move > max_places or move <= 0:
            print("please enter a number in range")
            continue
        return move

def enter_mtrx(board, move, current_player):
    columns = len(board[0])
    row = (move - 1) // columns
    column = (move - 1) % columns
    if board[row][column] == " ":
        board[row][column] = current_player
        return True
    else:
        return False

def player_turn(board, current_player, player_name):
    move_successful = False
    while not move_successful:
        move = valid_input(board, player_name)
        enter_move = enter_mtrx(board, move, current_player)
        if not enter_move:
            print("the place in not free. enter a guess in a free place")
        else:
            move_successful = True

def winner(board):
    for x in range(len(board)):
        first_value = board[x][0]
        if first_value == " ":
            continue
        winner = True
        for y in range(1, len(board)):
            if board[x][y] != first_value:
                winner = False
                break
        if winner:
            return first_value

    for x in range(len(board)):
        first_value = board[0][x]
        if first_value == " ":
            continue
        winner = True
        for y in range(1, len(board)):
            if board[y][x] != first_value:
                winner = False
                break
        if winner:
            return first_value

    first_value_diag1 = board[0][0]
    if first_value_diag1 != " ":
        winner = True
        for y in range(1, len(board)):
            if board[y][y] != first_value_diag1:
                winner = False
                break
        if winner:
            return first_value_diag1

    first_value_diag2 = board[0][len(board) - 1]
    if first_value_diag2 != " ":
        winner = True
        for x in range(1, len(board)):
            if board[x][len(board) -1 -x] != first_value_diag2:
                winner = False
                break
        if winner:
            return first_value_diag2
    return None

def tie(board):
    for row in board:
        for block in row:
            if block == " ":
                return False
    return True

if __name__ == '__main__':
    while True:
        try:
            is_vs_computer = int(input("to play against the computer - press 1. player vs player - press 2."))
            if is_vs_computer not in [1, 2]:
                print("please enter a valid input - (1/2)")
                continue
            choice = (is_vs_computer == 1)
            break
        except ValueError:
            print("please enter a number - (1/2)")
    player_1_name = input("player 1, please enter your name: ")
    player_1_symbol = input("player 1,please enter your symbol (x/0). "
                            "if you want the computer to pick a symbol - press enter ").upper()
    while True:
        if player_1_symbol in ["X", "O", ""]:
            break
        else:
            player_1_symbol = input("enter a valid symbol - X , O, or enter").upper()
    if choice:
        player_2_name = "computer"
    else:
        player_2_name = input("player 2, please enter your name: ")
    if player_1_symbol == "":
        player_1_symbol = random.choice(["X", "O"])
        print(f"{player_1_name}, your symbol is, {player_1_symbol}")
    if player_1_symbol == "X":
        player_2_symbol = "O"
    else:
        player_2_symbol = "X"

    while True:
        game_board = [
            [" ", " ", " "],
            [" ", " ", " "],
            [" ", " ", " "]
        ]
        main_loop(game_board, choice, player_1_name, player_2_name, player_1_symbol, player_2_symbol)
        play_again = input("press y to play again. press any other key to finish ").upper()
        if play_again != "Y":
            print("thank you for playing! good bye")
            break


