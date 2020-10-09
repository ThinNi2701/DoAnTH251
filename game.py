import pygame
import os

from dinosaur import Dinosaur

WIDTH = 1300
HEIGHT = 700
IMAGE_SIZE = 64

floor_image = pygame.transform.scale(pygame.image.load(os.path.join("assets/floor-1.png")),
                                     (WIDTH, 30))


class Game:
    def __init__(self):
        self.width = WIDTH
        self.height = HEIGHT
        self.image_size = IMAGE_SIZE
        pygame.init()
        self.win = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Genetic Dinosaurs")
        self.background_color = (231, 231, 231)
        self.background1_x = 0
        self.background2_x = self.width
        self.dinosaur = Dinosaur(self.height)

    def draw(self):
        self.win.fill(self.background_color)
        # background 1
        self.win.blit(floor_image, (self.background1_x, self.height // 2 + self.image_size - 5))
        # background 2
        self.win.blit(floor_image, (self.background2_x, self.height // 2 + self.image_size - 5))

        self.dinosaur.draw(self.win, self.height)

    def play(self):
        pygame.display.update()
        clock = pygame.time.Clock()

        run = True
        while run:
            clock.tick(60)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False

            keys = pygame.key.get_pressed()
            if keys[pygame.K_SPACE]:
                self.dinosaur.is_jumping = True
            self.dinosaur.move()

            self.background1_x -= 5
            self.background2_x -= 5
            if self.background1_x < - self.width:
                self.background1_x = self.width
            if self.background2_x < - self.width:
                self.background2_x = self.width


            self.draw()
            pygame.display.update()

        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.play()
