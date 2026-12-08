import pygame, sys
from settings import *
from level import Level
class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((screen_width, screen_height))
        self.clock = pygame.time.Clock()
        pygame.display.set_caption("Walmart Stardew Valley")
        self.level = Level()

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit() # The sys is required to exit the program properly when the window is closed.

            dt = self.clock.tick(120) / 1000  # Delta time in seconds
            pygame.display.update()
            self.level.run(dt)
if __name__ == '__main__':
    game = Game()
    game.run()

    #52.26 minutes on tutor