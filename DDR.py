import pygame

pygame.init()
pygame.font.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("DDR")
clock = pygame.time.Clock()

running = True
button = pygame.Rect(400, 300, 150, 50)
button.center = (400, 300)
font = pygame.font.Font("Orbitron-VariableFont_wght.ttf", 40)
text = font.render("PLAY", True, (255, 255, 255))
text_rect = text.get_rect(center=(400, 300))
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if button.collidepoint(event.pos):
                print("test")

    screen.fill((0,0,0))
    pygame.draw.rect(screen, (70, 130, 180), button)
    screen.blit(text, text_rect)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()