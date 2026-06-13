import copy
import Config

class Sudoku:

    def __init__(self, board):
        self.board = copy.deepcopy(board)
        #self.correct_board = copy.deepcopy(correct_board)
        self.incorrect_moves = {}
        self.missing_numbers_in_board = {
            1 : 9,
            2 : 9,
            3 : 9,
            4 : 9,
            5 : 9,
            6 : 9,
            7 : 9,
            8 : 9,
            9 : 9
        }
        self.update_missing_numbers()
        self.lives = Config.Config.LIVES_START

    #gettery
    def get_board(self):
        return self.board

    def get_incorrect_moves(self):
        return self.incorrect_moves

    def get_lives(self):
        return self.lives

    def get_missing_numbers_in_board(self):
        return self.missing_numbers_in_board

    #szukanie pustej pozycji na planszy
    def find_empty(self, board):
        for r in range(9):
            for c in range(9):
                if board[r][c] is None:
                    return (r, c)
        return None

    #obliczanie ile liczb brakuje na planszy (poczatkowe)
    def update_missing_numbers(self):
        for r in self.board:
            for c in r:
                if c is not None:
                    self.missing_numbers_in_board[c] -= 1

    #aktualizowanie ilosci brakujacych liczb
    def update_single_missing_number(self, number):
        self.missing_numbers_in_board[number] -= 1

    #wykonanie ruchu oraz sprawdzenie czy ruch jest poprawny
    def make_move(self, row, col, value):
        if self.board[row][col] is not None:
            return False

        if not self.is_move_correct(row, col, value):
            self.incorrect_moves[(row, col)] = value
            if self.lives > 0:
                self.lives -= 1
            return False
        else:
            self.board[row][col] = value
            if(row, col) in self.incorrect_moves:
                del self.incorrect_moves[(row, col)]
            return True

    #sprawdzenie czy istenie kombinacja w ktorej plansza ma rozwiazanie
    def solve(self, board):
        empty_spot = self.find_empty(board)

        if not empty_spot:
            return True

        row, col = empty_spot

        for num in range(1, 10):
            if self.move_simply_correct(board, row, col, num):
                board[row][col] = num

                if self.solve(board):
                    return True

                board[row][col] = None

        return False

    #sprawdzenie czy ruch
    def is_move_correct(self, row, col, number):
        if not self.move_simply_correct(self.board, row, col, number):
            self.incorrect_moves[(row, col)] = number
            return False
        temp_board = copy.deepcopy(self.board)
        temp_board[row][col] = number
        if not self.solve(temp_board):
            self.incorrect_moves[(row, col)] = number
            return False
        self.update_single_missing_number(number)
        return True

    #proste sprawdzenie czy ruch jest poprawny tzn. (czy ta liczba znajduje sie w kolumnie, wierszu lub w kwadracie
    def move_simply_correct(self, board, row, col, number):
        if board[row][col] is not None:
            return False

        for c in range(9):
            if c != col and board[row][c] == number:
                return False

        for r in range(9):
            if r != row and board[r][col] == number:
                return False

        start_row = (row // 3) * 3
        start_col = (col // 3) * 3
        for r in range(start_row, start_row + 3):
            for c in range(start_col, start_col + 3):
                if(r != row or c != col) and board[r][c] == number:
                    return False
        return True

    #czy sudoku jest wypełnione
    def is_finished(self):
        for i in range(1, 10):
            if self.missing_numbers_in_board[i] >= 1:
                return False
        return True
