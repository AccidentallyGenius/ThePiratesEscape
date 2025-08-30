"""
ICD2O7-1
Armaan & Subu
Pirate's Escape: Zombie Movement
"""

import pygame


def track(char_x, char_y, pirate_x, pirate_y):
    pirate_y += 50
    pirate_x += 50

    if pirate_x > char_x:
        char_x += 0.25
    elif pirate_x < char_x:
        char_x -= 0.25

    if pirate_y > char_y:
        char_y += 0.25
    elif pirate_y < char_y:
        char_y -= 0.25

    return char_x, char_y


def frames(zombie_frame_num, zombie_last_update, zombie_walk_cooldown):
    current_time = pygame.time.get_ticks()

    if current_time - zombie_last_update >= zombie_walk_cooldown:
        zombie_frame_num += 1
        if zombie_frame_num > 3:
            zombie_frame_num = 0

        zombie_last_update = current_time

    return zombie_frame_num, zombie_last_update
