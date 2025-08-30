"""
ICD2O7-1
Armaan & Subu
Pirate's Escape: Movement
"""

import pygame


def movement(keys, last_update, pirate_run_cooldown, pirate_run_frame, screen,
             pirate, pirate_run, pirate_run_reverse, pirate_x, pirate_y):

    # Check if "w", "a", "s", or "d" is pressed
    if keys[pygame.K_w] or keys[pygame.K_a] or keys[pygame.K_s] or keys[pygame.K_d]:

        # Check if "w", "a", or "d" is pressed
        if keys[pygame.K_w] or keys[pygame.K_s] or keys[pygame.K_d]:
            # Get time to map animations
            current_time = pygame.time.get_ticks()

            # Check if both times are correct
            if current_time - last_update >= pirate_run_cooldown:
                # Advance to the next animation frame
                pirate_run_frame = (pirate_run_frame + 1) % len(pirate_run)
                # Update time
                last_update = current_time

            # BLIT pirate
            screen.blit(pirate_run[pirate_run_frame], (pirate_x, pirate_y))

        # Check if "s", "a", or "d" is pressed
        elif keys[pygame.K_w] or keys[pygame.K_s] or keys[pygame.K_a]:
            # Get time to map reverse animations
            current_time = pygame.time.get_ticks()

            # Check if both times are correct
            if current_time - last_update >= pirate_run_cooldown:
                # Advance to the next reverse animation frame
                pirate_run_frame = (pirate_run_frame + 1) % len(pirate_run)
                # Update time
                last_update = current_time

            # BLIT reverse pirate
            screen.blit(pirate_run_reverse[pirate_run_frame], (pirate_x, pirate_y))

        # Change pirate x and y coordinate (with boundary checks)
        if keys[pygame.K_d] and pirate_x + 3 + pirate.get_width() <= 1000:
            pirate_x += 3
        if keys[pygame.K_a] and pirate_x - 3 >= 20:
            pirate_x -= 3
        if keys[pygame.K_s] and pirate_y + 3 + pirate.get_height() <= 520:
            pirate_y += 3
        if keys[pygame.K_w] and pirate_y - 3 >= 150:
            pirate_y -= 3

    # If keys aren't pressed
    else:
        # BLIT static pirate
        screen.blit(pirate, (pirate_x, pirate_y))

    return pirate_x, pirate_y, pirate_run_frame, last_update
