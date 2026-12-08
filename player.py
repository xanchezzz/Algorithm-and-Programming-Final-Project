
import pygame
from settings import *
from support import import_folder

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, group):
        super().__init__(group)

        self.import_assets()
        self.status = 'down_idle'
        self.frame_index = 0


        #general setup
        self.image = self.animations[self.status][self.frame_index]
        self.rect = self.image.get_rect(center = pos)
    #Movement attributes
        self.direction = pygame.math.Vector2()
        self.pos = pygame.math.Vector2(self.rect.center)
        self.speed = 200
    def import_assets(self):
        self.animations = {'up': [], 'down': [], 'left': [], 'right': [], 
                        'right_idle': [], 'left_idle': [], 'up_idle': [], 'down_idle': [],
                        'right_hoe': [], 'left_hoe': [], 'up_hoe': [], 'down_hoe': [],
                        'right_water': [], 'left_water': [], 'up_water': [], 'down_water': [],
                        'right_axe': [], 'left_axe': [], 'up_axe': [], 'down_axe': []}
        for animation in self.animations.keys():
            full_path = f'graphics/character/' + animation #It creates a full path to the folder containing the animation frames for the current animation.
            self.animations[animation] = import_folder(full_path) #It imports all the frames in the folder and stores them in the animations dictionary under the current animation key.
    def animate(self, dt):
        self.frame_index += 4 * dt
        if self.frame_index >= len(self.animations[self.status]):
            self.frame_index = 0
        self.image = self.animations[self.status][int(self.frame_index)]

    def input(self):
        keys = pygame.key.get_pressed() #Keys is a list of all the keys on the keyboard, and pygame.key.get_pressed() returns a list of booleans indicating whether each key is currently pressed or not.
        if keys[pygame.K_UP]:
            self.direction.y = -1
            self.status = 'up'
        elif keys[pygame.K_DOWN]:
            self.direction.y = 1
            self.status = 'down'
        else:
            self.direction.y = 0
        if keys[pygame.K_LEFT]:
            self.direction.x = -1
            self.status = 'left'
        elif keys[pygame.K_RIGHT]:
            self.direction.x = 1
            self.status = 'right'
        else:
            self.direction.x = 0 #Stop the player from moving when no keys are pressed by setting the direction to 0.
    def get_status(self):
        #idle status
        if self.direction.magnitude() == 0: #It checks if the direction vector has a magnitude (length) of 0, which means the player is not moving.
            if not 'idle' in self.status and not 'hoe' in self.status and not 'water' in self.status and not 'axe' in self.status:
                self.status = self.status.split('_')[0] + '_idle'
    def move(self, dt):
        if self.direction.magnitude() != 0: #It checks if the direction vector has a magnitude (length) greater than 0, which means the player is moving.
            self.direction = self.direction.normalize() #It normalizes the direction vector to ensure that diagonal movement is not faster than horizontal or vertical movement.

        # Horizontal movement
        self.pos.x += self.direction.x * self.speed * dt
        self.rect.centerx = round(self.pos.x)

        # Vertical movement
        self.pos.y += self.direction.y * self.speed * dt
        self.rect.centery = round(self.pos.y)
    def update(self, dt):
        self.input()
        self.move(dt)
        self.animate(dt)
        self.get_status()