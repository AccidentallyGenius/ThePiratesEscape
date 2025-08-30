"""
ICD2O7-1
Armaan & Subu
Pirate's Escape: Sprites
"""

import pygame


class Pirate(pygame.sprite.Sprite):
    def __init__(self, image_path, char_x, char_y, rect_width, rect_height, health):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(image_path).convert_alpha(), (150, 150))
        self.rect = self.image.get_rect()
        self.rect.topleft = (char_x, char_y)
        self.collide = pygame.Rect(char_x, char_y, rect_width, rect_height)
        self.char_x = char_x
        self.char_y = char_y
        self.health = health

    def update_rect(self):
        self.rect.topleft = (self.char_x, self.char_y)
        self.collide.center = self.rect.center


class Interactable(pygame.sprite.Sprite):
    def __init__(self, image_path, char_x, char_y, rect_width, rect_height, height, width):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(image_path).convert_alpha(), (height, width))
        self.char_x = char_x
        self.char_y = char_y
        self.rect = pygame.Rect(char_x, char_y, rect_width, rect_height)

    def update_rect(self):
        self.rect.topleft = (self.char_x, self.char_y)


class Zombie(pygame.sprite.Sprite):
    def __init__(self, image_path, char_x, char_y, rect_width, rect_height, width, height, health):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(image_path).convert_alpha(), (height, width))
        self.char_x = char_x
        self.char_y = char_y
        self.rect = pygame.Rect(char_x, char_y, rect_width, rect_height)
        self.health = health

    def update_rect(self):
        self.rect.topleft = (self.char_x, self.char_y)
        self.rect.center = self.rect.center


class Button:
    def __init__(self, button_x, button_y, button_width, button_height):
        self.rect = pygame.Rect(button_x, button_y, button_width, button_height)
        self.button_x = button_x
        self.button_y = button_y

    def draw_button(self, screen, text, button_colour, button_hover_colour, font, font_colour):
        mouse_position = pygame.mouse.get_pos()
        if self.rect.collidepoint(mouse_position):
            pygame.draw.rect(screen, button_hover_colour, self.rect)

        else:
            pygame.draw.rect(screen, button_colour, self.rect)
        text_surf = font.render(text, True, font_colour)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)
