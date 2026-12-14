from typing import List

class Solution:
    def validTicTacToe(self, board: List[str]) -> bool:
        def check_winner(player):
            for i in range(3):
                if all(board[i][j] == player for j in range(3)):
                    return True
                if all(board[j][i] == player for j in range(3)):
                    return True
            if board[0][0] == board[1][1] == board[2][2] == player:
                return True
            if board[0][2] == board[1][1] == board[2][0] == player:
                return True
            return False

        x_count = sum(row.count('X') for row in board)
        o_count = sum(row.count('O') for row in board)

        if o_count > x_count or x_count > o_count + 1:
            return False

        x_win = check_winner('X')
        o_win = check_winner('O')

        if x_win and o_win:
            return False

        if x_win and x_count != o_count + 1:
            return False

        if o_win and x_count != o_count:
            return False

        return True
