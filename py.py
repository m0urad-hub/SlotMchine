import pygame
import random

def run_slot_machine():
    pygame.init()
    

    WIDTH, HEIGHT = 500, 400
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Slot Machine")

    clock = pygame.time.Clock()


    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    RED = (200, 0, 0)
    GREEN = (0, 200, 0)
    BLUE = (0, 0, 200)
    YELLOW = (200, 200, 0)


    symbols = [RED, GREEN, BLUE, YELLOW]


    slots = [random.choice(symbols) for _ in range(3)]

    button_rect = pygame.Rect(180, 300, 140, 50)

    running = True
    spinning = False
    spin_time = 0

    while running:
        screen.fill(WHITE)

        # Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    spinning = True
                    spin_time = pygame.time.get_ticks()

        if spinning:
            if pygame.time.get_ticks() - spin_time < 1000: # spin for 1 second
                slots = [random.choice(symbols) for _ in range(3)]
            else:
                spinning = False


        for i in range(3):
            pygame.draw.rect(screen, BLACK, (100 + i*100, 100, 80, 80), 2)
            pygame.draw.rect(screen, slots[i], (105 + i*100, 105, 70, 70))


        pygame.draw.rect(screen, BLACK, button_rect)
        font = pygame.font.SysFont(None, 30)
        text = font.render("SPIN", True, WHITE)
        screen.blit(text, (button_rect.x + 35, button_rect.y + 15))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


# Run it
run_slot_machine()