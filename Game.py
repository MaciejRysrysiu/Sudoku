import pygame
import sys
import Sudoku
import Config
import Interfejs
import Boards
import Menu

class Game:
    def __init__(self):
        pygame.init()
        #klasy
        self.Config = Config.Config
        self.Sudoku = Sudoku.Sudoku
        self.Interfejs = Interfejs.Interfejs

        #ekran
        self.screen = pygame.display.set_mode((self.Config.SCREEN_WIDTH, self.Config.SCREEN_HEIGHT))
        pygame.display.set_caption(self.Config.TITLE)
        self.running = True
        self.clock = pygame.time.Clock()
        self.interface = self.Interfejs(self.screen)
        self.boards = Boards.Boards()
        self.menu = Menu.Menu(self.screen)

        self.state = "MENU"

        self.sudoku = None
        self.selected_number = None
        self.start_ticks = 0
        self.game_over = False
        self.is_win = False
        self.final_time = "00:00"

    #uruchamianie programu
    def start_game(self, difficulty):
        start_board = self.boards.get_random_board(difficulty)
        self.sudoku = self.Sudoku(start_board)
        self.selected_number = None
        self.start_ticks = pygame.time.get_ticks()
        self.game_over = False
        self.is_win = False
        self.state = "GAME"

    #petle gry
    def run(self):
        while self.running:
            self.handle_events()
            if self.state == "MENU":
                self.menu.draw()
            elif self.state == "GAME":
                if not self.game_over:
                    self.check_game_status()
                self.draw()
            pygame.display.flip()
            self.clock.tick(self.Config.FPS)
        pygame.quit()
        sys.exit()

    #sprawdza czy gra zakonczyła się
    def check_game_status(self):
        if self.sudoku.get_lives() <= 0:
            self.game_over = True
            self.is_win = False
            self.save_final_time()
            return
        if self.sudoku.is_finished():
            self.game_over = True
            self.is_win = True
            self.save_final_time()

    #zapisanie czasu zwyciestwa
    def save_final_time(self):
        second_result = (pygame.time.get_ticks() - self.start_ticks) // 1000
        minutes = second_result // 60
        seconds = second_result % 60
        self.final_time = f"{minutes:02}:{seconds:02}"

    #przechwytywanie eventow w grze
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                if self.game_over:
                    if event.key == pygame.K_SPACE:
                        self.return_to_menu()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:

                    if self.state == "MENU":
                        difficulty = self.menu.get_clicked_difficulty(event.pos)
                        if difficulty:
                            self.start_game(difficulty)
                    elif self.state == "GAME":
                        self.handle_click(event.pos)

    #powrot do menu gdy użytkownik na koniec gry naciśnie spacje
    def return_to_menu(self):
        print("powrót do menu")
        self.state = "MENU"
        self.game_over = False

    #rysowanie okna oraz czasu
    def draw(self):
        self.screen.fill(self.Config.COLOR_BG)
        main_board = self.sudoku.get_board()
        incorrect_board = self.sudoku.get_incorrect_moves()
        missing_numbers = self.sudoku.get_missing_numbers_in_board()

        lives = self.sudoku.get_lives()
        if self.game_over:
            time = self.final_time
        else:
            seconds_start = (pygame.time.get_ticks() - self.start_ticks) // 1000
            minutes = seconds_start // 60
            seconds = seconds_start % 60
            time = f"{minutes:02}:{seconds:02}"

        self.interface.draw(main_board, incorrect_board, self.selected_number, missing_numbers, lives, time)

        if self.game_over:
            self.interface.draw_result(self.is_win, self.final_time)

        pygame.display.flip()

    #obsługa klikniec myszki
    def handle_click(self, pos):
        if self.game_over:
            return
        count = self.sudoku.get_missing_numbers_in_board()
        clicked_button = self.interface.get_clicked_button(pos)
        if clicked_button is not None:
            if count.get(clicked_button, 0) == 0:
                return
            if self.selected_number == clicked_button:
                self.selected_number = None
            else:
                self.selected_number = clicked_button
            return
        clicked_grid = self.interface.get_clicked_grid(pos)
        if clicked_grid is not None:
            row, col = clicked_grid
            if self.selected_number is not None:
                success = self.sudoku.make_move(row, col, self.selected_number)
                if success:
                    print("wstawiono ", self.selected_number, "w pole: ", row, col, )
                    new_counts = self.sudoku.get_missing_numbers_in_board()
                    left_to_place = new_counts.get(self.selected_number, 0)
                    if left_to_place == 0:
                        print("skapletowane wszytskie:", self.selected_number)
                        self.selected_number = None

                else:
                    print("nieprawidlowa liczba")
            else:
                print("najpierw wybierz liczbe")


if __name__ == '__main__':
    game = Game()
    game.run()

