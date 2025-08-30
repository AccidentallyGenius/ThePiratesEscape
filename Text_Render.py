"""
ICD2O7-1
Armaan & Subu
Pirate's Escape: Text Renderer
"""

def text_render(surface, text, pos, width, font, color):
    words = text.split(' ')
    lines = []
    current_line = []
    current_width = 0
    max_word_height = 0

    for word in words:
        word_width, word_height = font.size(word + ' ')
        if current_width + word_width <= width:
            current_line.append(word)
            current_width += word_width
            max_word_height = max(max_word_height, word_height)
        else:
            lines.append(' '.join(current_line))
            current_line = [word]
            current_width = word_width
            max_word_height = word_height

    lines.append(' '.join(current_line))

    x, y = pos
    for line in lines:
        rendered_line = font.render(line, True, color)
        surface.blit(rendered_line, (x, y))
        y += max_word_height  # Use max_word_height for spacing between lines
