import pygame
import random
import sys

class RNGcode:
    def __init__(self, low=1, high=67):
        self.low = low
        self.high = high

    def generate(self):
        return random.randint(self.low, self.high)

class skillbasedguessinggame:
    def __init__(self):
        pygame.init()
        self.WIDTH, self.HEIGHT = 600, 400
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Welcome to D1 Gambling!!")

        self.GREEN = (60, 200, 120)
        self.BLACK = (0, 0, 0)
        self.BLUE = (70, 120, 255)
        self.LIGHT_RED = (255, 150, 150)

        self.font = pygame.font.Font(None, 34)
        self.big_font = pygame.font.Font(None, 48)

        self.generator = RNGcode()
        self.target = self.generator.generate()

        self.user_input = ""
        self.message = "Guess a number between 1 and 67!"
        self.game_over = False

    def draw_text(self, text, font, color, x, y):
        surf = font.render(text, True, color)
        rect = surf.get_rect(center=(x, y))
        self.screen.blit(surf, rect)

    def reset(self):
        self.target = self.generator.generate()
        self.user_input = ""
        self.message = "Feeling lucky?! *malicious laugh*!"
        self.game_over = False

    def run(self):
        while True:
            self.screen.fill(self.LIGHT_RED)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if not self.game_over:
                        if event.key == pygame.K_RETURN and self.user_input:
                            guess = int(self.user_input)
                            if guess < self.target:
                                self.message = "OOH ur almost there! - try *one* higher!"
                            elif guess > self.target:
                                self.message = "Alr now that's too high - Try lower"
                            else:
                                self.message = "You got it! Press W to play again."
                                self.game_over = True
                            self.user_input = ""
                        elif event.key == pygame.K_BACKSPACE:
                            self.user_input = self.user_input[:-1]
                        elif event.unicode.isdigit():
                            self.user_input += event.unicode
                    else:
                        if event.key == pygame.K_w:
                            self.reset()

            self.draw_text("Are u a gambler?!?!", self.big_font, self.BLUE, self.WIDTH // 2, 40)
            self.draw_text(self.message, self.font, self.BLACK, self.WIDTH // 2, 120)
            self.draw_text(f"Your guess: {self.user_input}", self.font, self.BLACK, self.WIDTH // 2, 180)

            if self.game_over:
                self.draw_text("ez money!", self.big_font, self.GREEN, self.WIDTH // 2, 260)

            pygame.display.flip()

# actually running the game
game = skillbasedguessinggame()
game.run()
