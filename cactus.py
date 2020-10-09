import pygame
import os

from constants import *

image = pygame.transform.scale(pygame.image.load(os.path.join("assets/CACTUS1.png")),
                                                (IMAGE_SIZE, IMAGE_SIZE))


class Cactus:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def move(self):
        self.x -= CACTUS_SCROLL_SPEED

    def draw(self, win):
        win.blit(image, (self.x - IMAGE_SIZE // 2, self.y - IMAGE_SIZE // 2))

