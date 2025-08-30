"""
ICD2O7-1
Armaan & Subu
Pirate's Escape: Riddles
"""

import sys
import pygame
import Pirate_Movement
from Riddle_Loader import riddle_loader
from Sprites import Pirate, Interactable
from Text_Render import text_render
import Pirate_Escape_Battle
import Pirate_Death_Screen


def lvl1():
    # Start pygame
    pygame.init()

    # Create and set screen conditions
    screen = pygame.display.set_mode((960, 540))
    pygame.display.set_caption("Pirate's Run")

    # Load static elements
    water = pygame.image.load("water.png").convert()
    water = pygame.transform.scale(water, (960, 540))
    ship = pygame.image.load("01_Bilge.png").convert_alpha()
    ship = pygame.transform.scale(ship, (952.5, 295.5))
    door = Interactable("dungeon_door.png", 900, 320, 24, 48, 30, 30)
    door.image = pygame.transform.scale(door.image, (96, 48))
    door.image = pygame.transform.rotate(door.image, 270)

    # Create instance of "Pirate" class and fill data
    pirate = Pirate("pirate_idle.png", 0, 300, 60, 90, 2000)

    # Create instance of "Interactable" class and fill data
    shoe = Interactable("ironpaws.png", 100, 250, 30, 30, 30, 30)
    bottle = Interactable("Bottle.png", 900, 250, 30, 30, 30, 30)
    chest = Interactable("chest.png", 250, 350, 30, 30, 30, 30)
    dubloon = Interactable("dubloon.png", 400, 440, 30, 30, 30, 30)
    compass = Interactable("compass.png", 450, 250, 30, 30, 30, 30)
    maps = Interactable("map.png", 650, 400, 30, 30, 30, 30)
    spyglass = Interactable("spyglass.png", 600, 300, 30, 30, 30, 30)
    cannon = Interactable("cannon.png", 850, 400, 30, 30, 30, 30)

    # Create a list of the "Interactables" to BLIT
    interact_list = [bottle, dubloon, chest, shoe, compass, maps, spyglass, cannon, door]

    key = Interactable("Key_4_GOLD.png", 496, 333, 21, 41, 16, 31)

    # Load pirate run animations
    pirate_run = [
        pygame.transform.scale(
            pygame.image.load("pirate-run(1).png"), (150, 150)),
        pygame.transform.scale(
            pygame.image.load("pirate-run(2).png"), (150, 150)),
        pygame.transform.scale(
            pygame.image.load("pirate-run(3).png"), (150, 150)),
        pygame.transform.scale(
            pygame.image.load("pirate-run(4).png"), (150, 150)),
        pygame.transform.scale(
            pygame.image.load("pirate-run(5).png"), (150, 150)),
        pygame.transform.scale(
            pygame.image.load("pirate-run(6).png"), (150, 150))
    ]

    pirate_run_reverse = [
        pygame.transform.scale(
            pygame.image.load("pirate-run(1)_reverse.png"), (150, 150)),
        pygame.transform.scale(
            pygame.image.load("pirate-run(2)_reverse.png"), (150, 150)),
        pygame.transform.scale(
            pygame.image.load("pirate-run(3)_reverse.png"), (150, 150)),
        pygame.transform.scale(
            pygame.image.load("pirate-run(4)_reverse.png"), (150, 150)),
        pygame.transform.scale(
            pygame.image.load("pirate-run(5)_reverse.png"), (150, 150)),
        pygame.transform.scale(
            pygame.image.load("pirate-run(6)_reverse.png"), (150, 150))
    ]

    # Create boolean value to show or hide the clue and key
    show_clue = False
    key_collected = False

    # Load and set font
    font_path = "Freebooter Italic.ttf"
    font = pygame.font.Font(font_path, 20)
    timer_font = pygame.font.Font(font_path, 60)

    # Set the initial clue
    clue, interactable = riddle_loader()

    # Create a timer for the player
    timer = 1800

    # Create dimensions for text box
    clue_box_width = 300
    clue_box_height = 100
    clue_rect = pygame.Rect(350, 50, clue_box_width, clue_box_height)

    # Create dimensions for text box
    timer_box_width = 50
    timer_box_height = 50
    timer_rect = pygame.Rect(100, 50, timer_box_width, timer_box_height)

    # Get a time to map pirate animations, and set cooldown and frame number
    last_update = pygame.time.get_ticks()
    pirate_run_cooldown = 75
    pirate_run_frame = 0

    # Create a clock to map frame-rate
    clock = pygame.time.Clock()

    # Set loop condition
    running = True

    # Start main loop
    while running:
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
                # Check if "c" is pressed
                if event.key == pygame.K_c:
                    # Change value of "show_clue" to its opposite
                    show_clue = not show_clue

        # BLIT static elements
        screen.fill((0, 0, 0))
        screen.blit(water, (0, 0))
        screen.blit(ship, (5, 200))

        # BLIT game objects
        for interact in interact_list:
            screen.blit(interact.image, (interact.char_x, interact.char_y))

        # Check for any key-presses
        keys = pygame.key.get_pressed()

        # Change timer
        timer -= 1
        # Set text
        timer_text = str(round(timer / 60))
        # Draw the timer box
        pygame.draw.rect(screen, (224, 211, 175), timer_rect)
        # Render wrapped text
        text_render(screen, timer_text, (100, 45), 290, timer_font, (255, 0, 0))

        # Check if "show_clue" is True
        if show_clue:
            # Draw text box
            pygame.draw.rect(screen, (224, 211, 175), clue_rect)
            # Render wrapped text
            text_render(screen, clue, (350, 50), 290, font, (0, 0, 0))

        # Send needed data to the movement functions and get an output
        pirate.char_x, pirate.char_y, pirate_run_frame, last_update = Pirate_Movement.movement(
            keys, last_update, pirate_run_cooldown, pirate_run_frame, screen,
            pirate.image, pirate_run, pirate_run_reverse, pirate.char_x, pirate.char_y
        )

        # Check for collisions and print messages
        if len(interact_list) > 1:
            if pirate.collide.colliderect(shoe.rect) and interactable == "shoe":
                interact_list.remove(shoe)
                clue, interactable = riddle_loader()
            if pirate.collide.colliderect(bottle.rect) and interactable == "bottle":
                interact_list.remove(bottle)
                clue, interactable = riddle_loader()
            if pirate.collide.colliderect(chest.rect) and interactable == "chest":
                interact_list.remove(chest)
                clue, interactable = riddle_loader()
            if pirate.collide.colliderect(compass.rect) and interactable == "compass":
                interact_list.remove(compass)
                clue, interactable = riddle_loader()
            if pirate.collide.colliderect(dubloon.rect) and interactable == "dubloon":
                interact_list.remove(dubloon)
                clue, interactable = riddle_loader()
            if pirate.collide.colliderect(maps.rect) and interactable == "map":
                interact_list.remove(maps)
                clue, interactable = riddle_loader()
            if pirate.collide.colliderect(spyglass.rect) and interactable == "spyglass":
                interact_list.remove(spyglass)
                clue, interactable = riddle_loader()
            if pirate.collide.colliderect(cannon.rect) and interactable == "cannon":
                interact_list.remove(cannon)
                clue, interactable = riddle_loader()

        # Update all the rectangles
        pirate.update_rect()
        for interact in interact_list:
            interact.update_rect()

        if timer_text == "0":
            Pirate_Death_Screen.death_screen()

        if len(interact_list) == 1 and key_collected is False:
            clue = "You found everything! Get the key and go to the door!"
            # BLIT door key
            screen.blit(key.image, (key.char_x, key.char_y))

        if pirate.collide.colliderect(key.rect) and len(interact_list) == 1:
            key_collected = True
            clue = "Your got the key! Go to the door!"

        # Check if door is collided with
        if pirate.collide.colliderect(door.rect) and len(interact_list) == 1 and key_collected:
            # Transition to level 2
            Pirate_Escape_Battle.lvl2()

        # Update display
        pygame.display.update()
        # Cap frame-rate at 60fps
        clock.tick(60)


if __name__ == "__main__":
    lvl1()
