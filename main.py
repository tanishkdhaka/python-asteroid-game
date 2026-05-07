from constants import SCREEN_HEIGHT, SCREEN_WIDTH 
from logger import log_state
import pygame

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    while True :
        log_state()
        for event in pygame.event.get():
            pass
        screen.fill("black")
        pygame.display.flip()
    print(f"Starting Asteroids with pygame version: 2.6.1 Screen width: {SCREEN_WIDTH} Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
