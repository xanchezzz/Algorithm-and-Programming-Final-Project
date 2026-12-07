
import pygame
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, group):
        super().__init__(group)
        #general setup
        self.image = pygame.Surface((32, 64))
        self.image.fill('blue')
        self.rect = self.image.get_rect(center = pos)
    #Movement attributes
        self.direction = pygame.math.Vector2()
        self.pos = pygame.math.Vector2(self.rect.center)
        self.speed = 200    
    def input(self):
        keys = pygame.key.get_pressed() #Keys is a list of all the keys on the keyboard, and pygame.key.get_pressed() returns a list of booleans indicating whether each key is currently pressed or not.
        if keys[pygame.K_UP]:
            self.direction.y = -1
        elif keys[pygame.K_DOWN]:
            self.direction.y = 1
        else:
            self.direction.y = 0
        if keys[pygame.K_LEFT]:
            self.direction.x = -1
        elif keys[pygame.K_RIGHT]:
            self.direction.x = 1
        else:
            self.direction.x = 0 #Stop the player from moving when no keys are pressed by setting the direction to 0.
    def move(self, dt):
        self.pos += self.direction * self.speed * dt #It updates the player's position based on the direction, speed, and delta time.
        self.rect.center = self.pos #It updates the player's rect position to match the new position.
    def update(self, dt):
        self.input()
        self.move(dt)