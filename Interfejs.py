import sys
from turtledemo.penrose import start

import Boards
import Sudoku
import Config
import pygame
import random

class Interfejs:
    def __init__(self, screen):
        self.screen = screen
        self.Config = Config.Config
        self.Sudoku = Sudoku.Sudoku
        self.font_header = pygame.font.SysFont("Arial", 40)
        self.font_button = pygame.font.SysFont("Arial", 30)
        self.font_small = pygame.font.SysFont("Arial", 20)
        self.font_heart = pygame.font.SysFont("Segoe UI Symbol",  45)
        self.font_result = pygame.font.SysFont("Arial", self.Config.FONT_SIZE_RESULT,  bold=True)
        self.buttons = []
        self.CreateButtons()
        self.font_grid = pygame.font.SysFont("Arial", self.Config.FONT_SIZE_GRID)

    #tworzenie przyciskow
    def CreateButtons(self):
        total_buttons_width = (self.Config.BUTTON_COUNT * self.Config.BUTTON_WIDTH) + ((self.Config.BUTTON_COUNT - 1) * self.Config.BUTTON_MARGIN)
        start_x = (self.Config.SCREEN_WIDTH - total_buttons_width) // 2

        for i in range(self.Config.BUTTON_COUNT):
            x = start_x + i * (self.Config.BUTTON_WIDTH + self.Config.BUTTON_MARGIN)
            y = self.Config.BUTTON_START_Y
            rect = pygame.Rect(x, y, self.Config.BUTTON_WIDTH, self.Config.BUTTON_HEIGHT)
            self.buttons.append((rect, str(i + 1)))

    #rysowanie Interfajsu
    def draw(self, board, incorrect_moves, selected_number, missing_numbers, lives, play_time):
        self.DrawHeader(lives, play_time)
        self.DrawGrid()
        self.DrawNumbers(board, incorrect_moves)
        self.DrawButtons(selected_number, missing_numbers)

    #rysowanie nagłowka
    def DrawHeader(self, lives, play_time):
        text_surface = self.font_header.render("SUDOKU", True, self.Config.COLOR_TEXT)
        text_rect = text_surface.get_rect(center = (self.Config.SCREEN_WIDTH // 2, 40))
        self.screen.blit(text_surface, text_rect)

        timer_surf = self.font_button.render(play_time, True, self.Config.COLOR_TEXT)
        timer_rect = timer_surf.get_rect(bottomright = ((self.Config.SCREEN_WIDTH - 20), self.Config.TOP_MARGIN - 20))
        self.screen.blit(timer_surf, timer_rect)

        start_x = 30
        y_pos = self.Config.TOP_MARGIN - 50
        spacing = 40

        for i in range(self.Config.LIVES_START):
            if i < lives:
                symbol = "\u2665"
            else:
                symbol = "\u2661"

            heart_surf = self.font_heart.render(symbol, True, self.Config.COLOR_HEART)
            heart_rect = heart_surf.get_rect(topleft = (start_x + i * spacing, y_pos))
            self.screen.blit(heart_surf, heart_rect)

    #rysowanie siatki planszy sudoku
    def DrawGrid(self):
        for row in range(self.Config.GRID_ROW + 1):
            grubosc_lini = 3 if row % 3 == 0 else 1
            start_pos = (self.Config.GRID_START_X, self.Config.GRID_START_Y + row * self.Config.GRID_SIZE)
            end_pos = (self.Config.GRID_START_X + self.Config.GRID_WIDTH, self.Config.GRID_START_Y + row * self.Config.GRID_SIZE)
            pygame.draw.line(self.screen, self.Config.COLOR_GRID, start_pos, end_pos, grubosc_lini)

        for col in range(self.Config.GRID_COL + 1):
            grubosc_lini = 3 if col % 3 == 0 else 1
            start_pos = (self.Config.GRID_START_X + col * self.Config.GRID_SIZE, self.Config.GRID_START_Y)
            end_pos = (self.Config.GRID_START_X + col * self.Config.GRID_SIZE, self.Config.GRID_START_Y + self.Config.GRID_HEIGHT)
            pygame.draw.line(self.screen, self.Config.COLOR_GRID, start_pos, end_pos, grubosc_lini)

    #rysowanie przyciskow
    def DrawButtons(self, selected_number, missing_numbers):
        for rect, label in self.buttons:
            num = int(label)
            count_val = missing_numbers.get(num, 0)
            if num == selected_number:
                color = self.Config.COLOR_BUTTON_SELECTED
            elif count_val == 0:
                color = (60, 60, 60)
            else:
                color = self.Config.COLOR_GRID

            count_val = missing_numbers.get(num, 0)
            if count_val == 0 and num != selected_number:
                bg_color = (60, 60, 60)
            pygame.draw.rect(self.screen, color, rect, border_radius=8)
            pygame.draw.rect(self.screen, self.Config.COLOR_GRID, rect, 2, border_radius=8)

            text_surf = self.font_button.render(label, True, self.Config.COLOR_TEXT_ALT)
            text_rect = text_surf.get_rect(center=(rect.centerx, rect.centery - 10))
            self.screen.blit(text_surf, text_rect)

            if count_val > 0:
                small_text = self.font_small.render(str(count_val), True, (200, 200, 200))
                small_rect = small_text.get_rect(center = (rect.centerx, rect.centery + 16))
                self.screen.blit(small_text, small_rect)

    #rysowanie cyfr na siadce
    def DrawNumbers(self, board, incorrect_moves):

        for row in range(9):
            for col in range(9):
                val = board[row][col]
                is_error = False
                if val is None:
                    if(row, col) in incorrect_moves:
                        val = incorrect_moves[(row, col)]
                        is_error = True
                if val is not None or is_error:
                    color = self.Config.COLOR_TEXT_ERROR if is_error else self.Config.COLOR_TEXT
                    text_surf = self.font_grid.render(str(val), True, color)
                    grid_x = self.Config.GRID_START_X + col * self.Config.GRID_SIZE
                    grid_y = self.Config.GRID_START_Y + row * self.Config.GRID_SIZE

                    grid_rect = pygame.Rect(grid_x, grid_y, self.Config.GRID_SIZE, self.Config.GRID_SIZE)

                    text_rect = text_surf.get_rect(center = grid_rect.center)

                    self.screen.blit(text_surf, text_rect)

    #sprawdzanie ktora kratke wybrał użytkownik
    def get_clicked_grid(self, pos):
        x, y = pos

        if (self.Config.GRID_START_X <= x <= self.Config.GRID_START_X + self.Config.GRID_WIDTH) and (self.Config.GRID_START_Y <= y <= self.Config.GRID_START_Y + self.Config.GRID_HEIGHT):
            col = (x - self.Config.GRID_START_X) // self.Config.GRID_SIZE
            row = (y - self.Config.GRID_START_Y) // self.Config.GRID_SIZE
            return int(row), int(col)
        return None

    #sprawdzanie ktory przycisk wybrał użytkownik
    def get_clicked_button(self, pos):
        for rect, label in self.buttons:
            if rect.collidepoint(pos):
                return int(label)
        return None

    #rysowanie zakonczenie gry porazka / przegrana
    def draw_result(self, is_win, final_time):
        overlay = pygame.Surface((self.Config.SCREEN_WIDTH, self.Config.SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))

        if is_win:
            title_text = "WYGRANA"
            color = self.Config.COLOR_WIN
            result_text = f"twój czas: {final_time}"
        else:
            title_text = "PRZEGRANA"
            color = self.Config.COLOR_LOSE
            result_text = "Utracono wszytskie życia"

        center_x = self.Config.SCREEN_WIDTH // 2
        center_y = self.Config.SCREEN_HEIGHT // 2

        title_surf = self.font_result.render(title_text, True, color)
        title_rect = title_surf.get_rect(center=(center_x, center_y - 30))

        result_surf = self.font_header.render(result_text, True, self.Config.COLOR_TEXT_ALT)
        result_rect = result_surf.get_rect(center=(center_x, center_y + 40))

        self.screen.blit(title_surf, title_rect)
        self.screen.blit(result_surf, result_rect)

        info_surf = self.font_small.render("Naciśnij ESC, aby wyjść lub SPACJE, aby zagrać ponownie", True, (200, 200, 200))
        info_rect = info_surf.get_rect(center=(center_x, center_y + 100))
        self.screen.blit(info_surf, info_rect)





