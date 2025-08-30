"""
ICD2O7-1
Armaan & Subu
Pirate's Escape: Death Screen
"""

import pygame
import sys
from Text_Render import text_render


def death_screen():
    pygame.init()

    # Create and set screen conditions
    screen = pygame.display.set_mode((960, 540))
    pygame.display.set_caption("Pirate's Run")

    # Load and set font
    font_path = "Freebooter Italic.ttf"
    font = pygame.font.Font(font_path, 60)

    # Set text box
    text_box_width = 300
    text_box_height = 100
    custom_rect = pygame.Rect(320, 200, text_box_width, text_box_height)

    # Death message
    text = "You Died"

    while True:
        # Get all events in pygame
        for event in pygame.event.get():
            # Check for quit event
            if event.type == pygame.QUIT:
                # stop pygame
                pygame.quit()
                sys.exit()
            # Check for key press
            elif event.type == pygame.KEYDOWN:
                # Check if escape is pressed
                if event.key == pygame.K_ESCAPE:
                    # stop pygame
                    pygame.quit()
                    sys.exit()

        screen.fill((0, 0, 0))
        pygame.draw.rect(screen, (0, 0, 0), custom_rect)
        text_render(screen, text, (390, 250), text_box_width, font, (255, 0, 0))

        pygame.display.update()


if __name__ == '__main__':
    death_screen()
