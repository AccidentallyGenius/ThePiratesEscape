"""
ICD2O7-1
Armaan & Subu
Pirate's Escape: Menu
"""

import pygame
import sys
from Pirate_Escape_Riddles import lvl1
from Text_Render import text_render
from Intructions import instructions


def menu():
    # Initialize Pygame
    pygame.init()

    # Set up the display
    screen = pygame.display.set_mode((960, 540))
    pygame.display.set_caption("Menu")

    # Colors
    teal = (47, 86, 96)
    white = (255, 255, 255)
    button_colour = (70, 130, 180)
    button_hover = (100, 149, 237)

    # Font
    font = pygame.font.Font(None, 36)

    # Button function
    def draw_button(window, rect, text):
        mouse_position = pygame.mouse.get_pos()
        if rect.collidepoint(mouse_position):
            pygame.draw.rect(screen, button_hover, rect)
        else:
            pygame.draw.rect(screen, button_colour, rect)
        text_surf = font.render(text, True, white)
        text_rect = text_surf.get_rect(center=rect.center)
        window.blit(text_surf, text_rect)

    # Button rectangles
    button1 = pygame.Rect(400, 300, 200, 50)
    button2 = pygame.Rect(400, 400, 200, 50)

    # Page states
    PAGE_MENU = "menu"
    PAGE_GAME = "game"
    PAGE_INSTRUCTIONS = "instructions"

    # Current page
    current_page = PAGE_MENU

    text_box_width = 300
    text_box_height = 100
    custom_rect = pygame.Rect(350, 100, text_box_width, text_box_height)
    txt = "Pirate's Escape"

    # Page handling functions
    def show_menu():
        screen.fill(teal)  # Fill the screen with teal
        draw_button(screen, button1, "Play Game")
        draw_button(screen, button2, "Instructions")
        pygame.draw.rect(screen, (0, 124, 124), custom_rect)
        text_render(screen, txt, (410, 135), text_box_width, font, white)

    def handle_events():
        nonlocal current_page
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_pos = event.pos
                if current_page == PAGE_MENU:
                    if button1.collidepoint(mouse_pos):
                        current_page = PAGE_GAME
                    elif button2.collidepoint(mouse_pos):
                        current_page = PAGE_INSTRUCTIONS
        return True

    # Main loop
    running = True
    while running:
        running = handle_events()

        # Render the current page
        if current_page == PAGE_MENU:
            show_menu()
        elif current_page == PAGE_GAME:
            lvl1()
        elif current_page == PAGE_INSTRUCTIONS:
            instructions()

        pygame.display.flip()  # Update the display

    pygame.quit()
    sys.exit()


menu()
