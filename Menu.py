import pygame
import Config

class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont('Arial', 40)
        self.title_font = pygame.font.SysFont('Arial', 60)

        self.Config = Config.Config

        self.options = [("Łatwy","easy"), ("Średni", "medium"), ("Trudny", "hard"), ("Test", "test")]

        self.buttons = []
        self.create()

    #tworzenie przyciskow
    def create(self):
        center_x = self.Config.SCREEN_WIDTH // 2
        start_y = 300
        for i, (label, key) in enumerate(self.options):
            y = start_y + i * (self.Config.MENU_BUTTON_HIGHT + self.Config.MENU_BUTTON_GAP)
            rect = pygame.Rect(0, 0, self.Config.MENU_BUTTON_WIDTH, self.Config.MENU_BUTTON_HIGHT)
            rect.center = (center_x, y)

            self.buttons.append((rect, label, key))

    #rsowanie przyciskow oraz tytułu okna
    def draw(self):
        self.screen.fill(self.Config.COLOR_BG)

        title = self.title_font.render("Wybierz poziom", True, self.Config.COLOR_TEXT)
        title_rect = title.get_rect(center = (self.Config.SCREEN_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)

        mouse_pos = pygame.mouse.get_pos()
        for rect, label, key in self.buttons:
            if rect.collidepoint(mouse_pos):
                color = self.Config.MENU_BUTTON_HOVER
            else:
                color = self.Config.COLOR_MENU_BUTTON
            pygame.draw.rect(self.screen, color, rect, border_radius = 10)
            pygame.draw.rect(self.screen, (255, 255, 255), rect, 2, border_radius = 10)

            text = self.font.render(label, True, self.Config.COLOR_TEXT_ALT)
            rext_rect = text.get_rect(center = rect.center)
            self.screen.blit(text, rext_rect)

    #wybieranie poziomu trudnosci
    def get_clicked_difficulty(self, pos):
        for rect, label, key in self.buttons:
            if rect.collidepoint(pos):
                return key
        return None