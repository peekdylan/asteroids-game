from logger import log_state
import pygame

from constants import SCREEN_WIDTH, SCREEN_HEIGHT

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    while True:
   	 log_state()
    
   	 screen.fill("black")
    
   	 pygame.display.flip()	

if __name__ == "__main__":
    main()
