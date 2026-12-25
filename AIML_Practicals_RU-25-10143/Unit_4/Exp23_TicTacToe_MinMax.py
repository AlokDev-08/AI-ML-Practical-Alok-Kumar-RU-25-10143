# Name : Alok Kumar
# ERP : RU-25-10143
# Tic-Tac-Toe: you are O, computer (Min-Max) is X
from functools import lru_cache

WINS = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(b):
    for i, j, k in WINS:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]

@lru_cache(maxsize=None)
def minmax(b, player):
    w = winner(b)
    if w:
        return (1 if w == "X" else -1), None
    if " " not in b:
        return 0, None
    other = "O" if player == "X" else "X"
    moves = [(minmax(b[:i] + player + b[i+1:], other)[0], i) for i in range(9) if b[i] == " "]
    return max(moves) if player == "X" else min(moves)

def show(b):
    for r in range(0, 9, 3):
        print(" | ".join(b[i] if b[i] != " " else str(i + 1) for i in range(r, r + 3)))
    print()

board, player = " " * 9, "O"
while not winner(board) and " " in board:
    if player == "O":
        show(board)
        move = input("Your move (1-9): ")
        if move not in "123456789" or len(move) != 1 or board[int(move) - 1] != " ":
            print("Invalid move")
            continue
        i = int(move) - 1
    else:
        i = minmax(board, "X")[1]
    board = board[:i] + player + board[i+1:]
    player = "X" if player == "O" else "O"

show(board)
print(f"{winner(board)} wins" if winner(board) else "Draw")
