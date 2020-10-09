import pygame
import os

IMAGE_SIZE = 64
dinosaur_images = [pygame.transform.scale(pygame.image.load(os.path.join("assets/run" + str(i) + ".png")),
                                          (IMAGE_SIZE, IMAGE_SIZE)) for i in range(1, 3)]


class Dinosaur:
    def __init__(self, height):
        self.x = 10
        self.y = height // 2
        self.image_index = 0
        self.animation_count = 0
        self.is_jumping = False
        self.jump_count = 15

    def move(self):
        self.animation_count += 1
        if self.animation_count > 10 // len(dinosaur_images):
            self.animation_count = 0
            self.image_index += 1
            if self.image_index >= len(dinosaur_images):
                self.image_index = 0
        if self.is_jumping:
            if self.jump_count >= -15:
                self.y -= (self.jump_count * abs(self.jump_count)) * 0.125
                self.jump_count -= 1
            else:
                self.jump_count = 15
                self.is_jumping = False

    def draw(self, win, height):
        image = dinosaur_images[self.image_index]
        win.blit(image, (self.x, self.y))
