import pygame
import os

from constants import *

dinosaur_images = [pygame.transform.scale(pygame.image.load(os.path.join("assets/run" + str(i) + ".png")),
                                          (IMAGE_SIZE, IMAGE_SIZE)) for i in range(1, 3)]


class Dinosaur:
    def __init__(self):
        self.x = IMAGE_SIZE // 2 + 10
        self.y = HEIGHT // 2
        self.image_index = 0
        self.animation_count = 0
        self.is_jumping = False
        self.jump_count = JUMP_COUNT

    def move(self):
        self.animation_count += 1
        if self.animation_count > 10 // len(dinosaur_images):
            self.animation_count = 0
            self.image_index += 1
            if self.image_index >= len(dinosaur_images):
                self.image_index = 0

        if self.is_jumping:
            if self.jump_count >= -JUMP_COUNT:
                self.y -= (self.jump_count * abs(self.jump_count)) * abs(self.jump_count)/90
                # if self.y > HEIGHT//2:
                #    self.y = HEIGHT//2
                self.jump_count -= 1
            else:
                self.jump_count = JUMP_COUNT
                self.is_jumping = False

    def collide(self, cactus_list):
        for cactus in cactus_list:
            if self.x < cactus.x + IMAGE_SIZE and self.x + IMAGE_SIZE > cactus.x \
                    and self.y < cactus.y + IMAGE_SIZE and self.y + IMAGE_SIZE > cactus.y:
                return True

    def draw(self, win):
        image = dinosaur_images[self.image_index]
        win.blit(image, (self.x - IMAGE_SIZE // 2, self.y - IMAGE_SIZE // 2))
