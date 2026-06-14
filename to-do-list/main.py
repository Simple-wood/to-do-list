import pygame
from menu import start_menu
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FONT_SIZE, FONT_TYPE

pygame.init()

# Initialize the display with the specified dimensions
display = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Kishal's To-do List")
# Clock object for controlling frame rate
clock = pygame.time.Clock()
# Font object for rendering text
font = pygame.font.SysFont(FONT_TYPE, FONT_SIZE, True)

def main():
    """Entry point for the application."""
    start_menu(display, clock, font)

if __name__ == '__main__':
    main()  