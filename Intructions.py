"""
ICD2O7-1
Armaan & Subu
Pirate's Escape: Instructions
"""

import pygame
import sys
from Text_Render import text_render


def instructions():
    pygame.init()

    # Set up the display
    screen = pygame.display.set_mode((960, 540))
    pygame.display.set_caption("Instructions")

    # Initialises font
    title_font = pygame.font.Font(None, 60)
    font = pygame.font.Font(None, 36)

    # Sets text box  dimensions and details
    title_box_width = 300
    title_box_height = 100
    title_rect = pygame.Rect(350, 100, title_box_width, title_box_height)
    title = "Instructions"

    # More dimensions and instructions
    text_box_width = 800
    text_box_height = 400
    text_rect = pygame.Rect(80, 130, text_box_width, text_box_height)
    rules = ("To play this game, you will need to use the 'w', 'a', 's', and, 'd' keys. "
             "These keys will move the pirate around the screen. It is important to not that "
             "the game can be exited by clicking 'escape' at any point. On level 1 you will be give "
             "30 seconds to find the answers to the clues and go to the correct object. Once you complete "
             "all the riddles you will get a key which you can use to progress to the next level. On level 2 "
             "you will be met with zombies, by pressing 'space' you can attack and kill the zombies. After that"
             " you will be given another key and will complete the game. To return back to the menu from this page "
             "press the 'space' key")

    # Main loop
    running = True


    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()

        if keys[pygame.K_SPACE]:
            import Menu
            Menu.menu()

        screen.fill((0, 124, 124))

        pygame.draw.rect(screen, (0, 124, 124), title_rect)
        text_render(screen, title, (370, 75), title_box_width, title_font, (255, 255, 255))

        pygame.draw.rect(screen, (0, 124, 124), text_rect)
        text_render(screen, rules, (80, 130), text_box_width, font, (255, 255, 255))

        pygame.display.flip()  # Update the display

    pygame.quit()
    sys.exit()
