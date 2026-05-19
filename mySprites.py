import pygame
import random

class Grass(pygame.sprite.Sprite):

    def __init__(self, screen, xpos, ypos, leng, wid):
        # Call the parent __init__() method
        pygame.sprite.Sprite.__init__(self)
        # Set the image and rect attributes
        self.image = pygame.image.load('grass.png')
        self.image = pygame.transform.scale(self.image, (leng, wid))
        self.rect = self.image.get_rect()
        self.rect.centerx = xpos
        self.rect.bottom = ypos

    def update(self, screen):
        pass


class Player(pygame.sprite.Sprite):

    def __init__(self, screen):
        # Call the parent __init__() method
        pygame.sprite.Sprite.__init__(self)
        # Set the image and rect attributes
        self.image = pygame.image.load('player.png')
        self.image = pygame.transform.scale(self.image, (40, 40))
        self.rect = self.image.get_rect()
        self.rect.centerx = 375
        self.rect.bottom = 425
        self.__screen = screen

        # Movement attributes
        self.__dx = 0
        self.__dy = 0
        self.__gravity = 1
        self.__on_ground = False

    def go_left(self):
        self.__dx = -5

    def go_right(self):
        self.__dx = 5

    def stop(self):
        self.__dx = 0

    def go_up(self):
        # Only allow jumping if on the ground
        if self.__on_ground:
            self.__dy = -15
            self.__on_ground = False

    def update(self, screen):
        # Apply gravity
        self.__dy += self.__gravity

        # Move horizontally
        self.rect.left += self.__dx

        # Keep player within screen bounds horizontally
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > screen.get_width():
            self.rect.right = screen.get_width()

        # Move vertically
        self.rect.top += self.__dy

        # Keep player above the bottom of the screen (ground level)
        if self.rect.bottom >= 450:
            self.rect.bottom = 450
            self.__dy = 0
            self.__on_ground = True

        # Keep player below the top of the screen
        if self.rect.top < 0:
            self.rect.top = 0
            self.__dy = 0


class Cherry(pygame.sprite.Sprite):

    def __init__(self, screen):
        # Call the parent __init__() method
        pygame.sprite.Sprite.__init__(self)
        # Set the image and rect attributes
        self.image = pygame.image.load('cherry.png')
        self.image = pygame.transform.scale(self.image, (30, 30))
        self.rect = self.image.get_rect()
        self.__screen = screen
        self.__reset()

    def __reset(self):
        # Random x position across the screen
        self.rect.centerx = random.randint(20, self.__screen.get_width() - 20)
        # Start above the screen at a random height
        self.rect.bottom = random.randint(-300, -10)
        # Random fall speed
        self.__dy = random.randint(2, 5)

    def update(self, screen):
        self.rect.top += self.__dy

        # If it falls off the bottom, reset to the top
        if self.rect.top > screen.get_height():
            self.__reset()


class Bomb(pygame.sprite.Sprite):

    def __init__(self, screen):
        # Call the parent __init__() method
        pygame.sprite.Sprite.__init__(self)
        # Set the image and rect attributes
        self.image = pygame.image.load('bomb.png')
        self.image = pygame.transform.scale(self.image, (30, 30))
        self.rect = self.image.get_rect()
        self.__screen = screen
        self.__reset()

    def __reset(self):
        # Random x position across the screen
        self.rect.centerx = random.randint(20, self.__screen.get_width() - 20)
        # Start above the screen at a random height
        self.rect.bottom = random.randint(-500, -50)
        # Random fall speed
        self.__dy = random.randint(3, 6)

    def update(self, screen):
        self.rect.top += self.__dy

        # If it falls off the bottom, reset to the top
        if self.rect.top > screen.get_height():
            self.__reset()
