import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Pygame Window with Image")
BG_COLOR = (255, 255, 255)
image = pygame.image.load("image.png")
image = pygame.transform.scale(image, (400, 300))
image_rect = image.get_rect(center=(800//2, 600//2))
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(BG_COLOR)
    screen.blit(image, image_rect)
    pygame.display.flip()

pygame.quit()