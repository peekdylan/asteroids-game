import pygame
import sys
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from logger import log_event, log_state


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    # Create sprite groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Set containers for each class
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)

    # Create game objects
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    dt = 0

    # Game loop
    while True:
        # Log game state for boot.dev testing
        log_state()

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Update all objects
        for obj in updatable:
            obj.update(dt)

        # Collision detection
        # Check if player hit any asteroids
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        
        # Check if any shots hit any asteroids
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    # Log the asteroid destruction event
                    log_event("asteroid_shot")
                    
                    # Split the asteroid (or kill it if it's small)
                    asteroid.split()
                    
                    # Remove the shot from the game
                    shot.kill()

        # Render
        screen.fill("black")
        
        for obj in drawable:
            obj.draw(screen)
        
        pygame.display.flip()

        # Frame rate control
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()