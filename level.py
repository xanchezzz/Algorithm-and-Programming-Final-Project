import pygame
from settings import *
from player import Player

class Level:
    def __init__(self):

        self.display_surface = pygame.display.get_surface() #It gets the display surface

        self.all_sprites = pygame.sprite.Group() #It creates a sprite group to hold all the sprites in the level

        self.setup() #It calls the setup method to create the player object and add it to the sprite group

    def setup(self):
        self.player = Player((640, 360), self.all_sprites ) #It creates a player object and adds it to the sprite group

    def run(self,delta_time):   
        self.display_surface.fill('black') #It fills the display surface with black color
        self.all_sprites.draw(self.display_surface) #It draws all the sprites in the sprite group onto the display surface
        self.all_sprites.update(delta_time)   
