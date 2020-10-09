import pygame


pygame.init()
width = 1300
height = 700
win = pygame.display.set_mode((width, height))
pygame.display.set_caption("Genetic Dinosaurs")
win.fill((255, 255, 255))
pygame.display.update()
clock = pygame.time.Clock()

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
