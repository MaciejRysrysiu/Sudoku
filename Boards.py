import random
import copy

class Boards:
    def __init__(self):
        self.boards = {
            "easy": [],
            "medium": [],
            "hard": [],
            "test": []
        }

        self.loadBoards()

    def loadBoards(self):
        test_1 = [
            [8, 2, 7, 9, 5, 1, 4, 3, 6],
            [4, 6, 5, 3, 8, 2, 1, 7, 9],
            [3, 1, 9, 7, 4, 6, 8, 2, 5],
            [2, 5, 6, 8, 1, 7, 3, 9, 4],
            [1, 4, 8, 2, 3, 9, 5, 6, 7],
            [9, 7, 3, 4, 6, 5, 2, 8, 1],
            [5, 9, 1, 6, 2, 8, 7, 4, 3],
            [7, 8, 4, 5, 9, 3, 6, 1, 2],
            [6, 3, 2, 1, 7, 4, 9, 5, None]
        ]
        self.boards["test"].append(test_1)
        easy_1 = [
            [5, 3, None, None, 7, None, None, None, None],
            [6, None, None, 1, 9, 5, None, None, None],
            [None, 9, 8, None, None, None, None, 6, None],
            [8, None, None, None, 6, None, None, None, 3],
            [4, None, None, 8, None, 3, None, None, 1],
            [7, None, None, None, 2, None, None, None, 6],
            [None, 6, None, None, None, None, 2, 8, None],
            [None, None, None, 4, 1, 9, None, None, 5],
            [None, None, None, None, 8, None, None, 7, 9]
        ]
        self.boards["easy"].append(easy_1)

        # --- POZIOM ŚREDNI ---
        medium_1 = [
            [None, None, None, 2, 6, None, 7, None, 1],
            [6, 8, None, None, 7, None, None, 9, None],
            [1, 9, None, None, None, 4, 5, None, None],
            [8, 2, None, 1, None, None, None, 4, None],
            [None, None, 4, 6, None, 2, 9, None, None],
            [None, 5, None, None, None, 3, None, 2, 8],
            [None, None, 9, 3, None, None, None, 7, 4],
            [None, 4, None, None, 5, None, None, 3, 6],
            [7, None, 3, None, 1, 8, None, None, None]
        ]
        self.boards["medium"].append(medium_1)

        # --- POZIOM TRUDNY ---
        # Mało podpowiedzi
        hard_1 = [
            [None, 2, None, None, None, None, None, None, None],
            [None, None, None, 6, None, None, None, None, 3],
            [None, 7, 4, None, 8, None, None, None, None],
            [None, None, None, None, None, 3, None, None, 2],
            [None, 8, None, None, 4, None, None, 1, None],
            [6, None, None, 5, None, None, None, None, None],
            [None, None, None, None, 1, None, 7, 8, None],
            [5, None, None, None, None, 9, None, None, None],
            [None, None, None, None, None, None, None, 4, None]
        ]
        self.boards["hard"].append(hard_1)

    def get_random_board(self, difficulty = "easy"):

        if difficulty not in self.boards:
            print("wybrana nieznany poziom trudnosci")
            difficulty = "easy"

        possible_boards = self.boards[difficulty]

        selected_board = random.choice(possible_boards)

        return copy.deepcopy(selected_board)
