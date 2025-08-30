"""
ICD2O7-1
Armaan & Subu
Pirate's Escape: Battle
"""

import sys
import pygame
import random
import Pirate_Movement
from Zombie_Movement import track, frames
from Text_Render import text_render
from Sprites import Pirate, Zombie, Interactable
from Pirate_Death_Screen import death_screen
from Pirate_Win_Screen import win_screen


def lvl2():
    # Start pygame
    pygame.init()

    # Create and set screen conditions
    screen = pygame.display.set_mode((960, 540))
    pygame.display.set_caption("Pirate's Run")

    # Load static elements
    water = pygame.image.load("water.png").convert()
    water = pygame.transform.scale(water, (960, 540))
    ship = pygame.image.load("04b_UpperDeck0.png").convert_alpha()
    ship = pygame.transform.scale(ship, (952.5, 295.5))

    # Create instance of "Pirate" class and fill data
    pirate = Pirate("pirate_idle.png", 100, 300, 60, 90, 100)

    # Create an instance of "Interactable" and fill the data
    key = Interactable("Key_4_GOLD.png", 566, 333, 10.5, 20.5, 16, 31)
    # # Set a boolean to keep track of key possession
    # key_collected = False

    # Create instance of "Zombie" class and fill data
    zombie1 = Zombie("tile000.png", 400, 300, 33, 68, 33, 68, 10)
    zombie2 = Zombie("tile000.png", 450, 315, 33, 68, 33, 68, 10)
    zombie3 = Zombie("tile000.png", 550, 330, 33, 68, 33, 68, 10)
    zombie4 = Zombie("tile000.png", 600, 345, 33, 68, 33, 68, 10)
    zombie5 = Zombie("tile000.png", 650, 360, 33, 68, 33, 68, 10)
    zombie6 = Zombie("tile000.png", 700, 375, 33, 68, 33, 68, 10)
    zombie7 = Zombie("tile000.png", 750, 390, 33, 68, 33, 68, 10)
    zombie8 = Zombie("tile000.png", 800, 405, 33, 68, 33, 68, 10)

    zombies = [zombie1, zombie2, zombie3, zombie4, zombie5, zombie6, zombie7, zombie8]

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

    pirate_attack = [
        pygame.transform.scale(pygame.image.load("attack_1.png"), (150, 150)),
        pygame.transform.scale(pygame.image.load("attack_2.png"), (150, 150)),
        pygame.transform.scale(pygame.image.load("attack_3.png"), (150, 150)),
        pygame.transform.scale(pygame.image.load("attack_4.png"), (150, 150)),
        pygame.transform.scale(pygame.image.load("attack_5.png"), (150, 150)),
        pygame.transform.scale(pygame.image.load("attack_6.png"), (150, 150)),
        pygame.transform.scale(pygame.image.load("attack_7.png"), (150, 150))
    ]

    zombie_walk = [
        pygame.transform.scale(
            pygame.image.load("tile000.png"), (33, 68)),
        pygame.transform.scale(
            pygame.image.load("tile001.png"), (33, 68)),
        pygame.transform.scale(
            pygame.image.load("tile002.png"), (33, 68)),
        pygame.transform.scale(
            pygame.image.load("tile003.png"), (33, 68)),
    ]

    # Get a time to map pirate animations, and set cooldown and frame number
    pirate_last_update = pygame.time.get_ticks()
    pirate_run_cooldown = 75
    pirate_run_frame = 0

    # Set variables to map the pirate attack animation
    pirate_attack_frame = 0
    pirate_attack_cooldown = 50
    pirate_attacking = False
    pirate_attack_start_time = 0

    # Set variables to map zombie animations
    zombie_last_update = pygame.time.get_ticks()
    zombie_frame_num = 0
    zombie_walk_cooldown = 200

    # Create dimensions for text box
    text_box_width = 300
    text_box_height = 100
    custom_rect = pygame.Rect(330, 50, text_box_width, text_box_height)

    # Load and set font
    font_path = "Freebooter Italic.ttf"
    font = pygame.font.Font(font_path, 20)

    # Create a timer and a cool down to map knock backs
    knock_back_timer = pygame.time.get_ticks()
    knock_back_cooldown = 150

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
                # Check if space is pressed for attack
                if event.key == pygame.K_SPACE:
                    # Set attack to True so that pirate doesn't take damage
                    pirate_attacking = True
                    # Reset the cool down
                    pirate_attack_start_time = pygame.time.get_ticks()
                    # Reset the frames
                    pirate_attack_frame = 0

        # BLIT static elements
        screen.fill((0, 0, 0))
        screen.blit(water, (0, 0))
        screen.blit(ship, (5, 200))

        # BLIT all the zombies
        for zombie in zombies:
            screen.blit(zombie_walk[zombie_frame_num], (zombie.char_x, zombie.char_y))
            # Change their positions to move closer to the pirate
            zombie.char_x, zombie.char_y = track(zombie.char_x, zombie.char_y, pirate.char_x, pirate.char_y)
            # Change the frame number for fluid animations
            zombie_frame_num, zombie_last_update = frames(zombie_frame_num, zombie_last_update, zombie_walk_cooldown)

        # Check for any key-presses
        keys = pygame.key.get_pressed()

        # Set pirate health
        health = f"Pirate Health: {str(round(pirate.health, 2))}"

        # Handle pirate attack animation
        if pirate_attacking:
            # Get current time map animations
            current_time = pygame.time.get_ticks()
            # If conditions are met
            if current_time - pirate_attack_start_time >= pirate_attack_cooldown:
                # Advance to the next frame
                pirate_attack_frame += 1
                # reset the cool down
                pirate_attack_start_time = current_time

            # If pirate is done attacking
            if pirate_attack_frame >= len(pirate_attack):
                # Set value to False so that pirate can take damage
                pirate_attacking = False
                # Reset frames
                pirate_attack_frame = 0
            # BLIT pirate onto the screen
            screen.blit(pirate_attack[pirate_attack_frame], (pirate.char_x, pirate.char_y))

            # Loop through all zombie iterations
            for zombie in zombies:
                # Check if a zombie collides with the pirate
                if pirate.collide.colliderect(zombie.rect):
                    # Lower the zombie's health
                    zombie.health -= 1
                    # Knock back the zombies
                    zombie.char_x += 60
                    zombie.char_y += 60
                # Check if zombie has 0 health
                if zombie.health == 0:
                    # Remove it from the list
                    zombies.remove(zombie)

        # If pirate isn't attacking
        else:
            # Send needed data to the movement functions and get an output
            pirate.char_x, pirate.char_y, pirate_run_frame, pirate_last_update = Pirate_Movement.movement(
                keys, pirate_last_update, pirate_run_cooldown, pirate_run_frame, screen,
                pirate.image, pirate_run, pirate_run_reverse, pirate.char_x, pirate.char_y)

        # Iterate through zombie list
        for zombie in zombies:
            # Check if the zombie collides with the pirate and if the pirate is attacking
            if zombie.rect.colliderect(pirate.collide) and not pirate_attacking:
                # Lower pirate health
                pirate.health -= 0.25
                # Get the current time to map knock backs
                current_time = pygame.time.get_ticks()
                # Check if enough time more time than the cooldown has passed since the last knock back
                if current_time - knock_back_timer >= knock_back_cooldown:
                    # Get a value to figure out knock back direction
                    pirate_knock_choice = random.choice(["plus", "minus"])
                    # Check if the value is plus
                    if pirate_knock_choice == "plus":
                        # Add to the pirate's position
                        pirate.char_x += 30
                        pirate.char_y += 30
                    # Check if the value is minus
                    elif pirate_knock_choice == "minus":
                        # Subtract from the pirates position
                        pirate.char_x -= 30
                        pirate.char_y -= 30
                    # Reset times
                    knock_back_cooldown = current_time

        # Check if the pirate's health is 0
        if pirate.health <= 0:
            # Go to the death screen
            death_screen()

        # Check if all zombies have died
        if len(zombies) == 0:
            health = "Get the key to finish the game!"
            screen.blit(key.image, (key.char_x, key.char_y))

        if pirate.collide.colliderect(key.rect) and len(zombies) == 0:
            pygame.time.wait(1000)
            win_screen()

        # Draw text box and text
        pygame.draw.rect(screen, (224, 211, 175), custom_rect)
        text_render(screen, health, (420, 80), 290, font, (0, 0, 0))

        # Update rectangles
        pirate.update_rect()
        for zombie in zombies:
            zombie.update_rect()

        # Update display
        pygame.display.update()
        # Cap frame-rate at 60fps
        clock.tick(60)


if __name__ == "__main__":
    lvl2()
