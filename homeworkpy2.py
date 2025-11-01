import pygame
import sys

# Initialize pygame
pygame.init()

# Window settings
WINDOW_WIDTH, WINDOW_HEIGHT = 640, 480
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("My first ever game screen")

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)

# Rectangle settings
rect_width, rect_height = 200, 100
rect_x = (WINDOW_WIDTH - rect_width) // 2
rect_y = (WINDOW_HEIGHT - rect_height) // 2
rect = pygame.Rect(rect_x, rect_y, rect_width, rect_height)

# Font and text
font = pygame.font.Font(None, 48)  # Default font, size 48
text = font.render("Hello, Pygame!", True, (0, 0, 0))  # Black text
text_rect = text.get_rect(center=(WINDOW_WIDTH // 2, 100))  # Positioned near top center

# Game loop
running = True

