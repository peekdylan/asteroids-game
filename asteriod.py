import pygame
import random
from asteroid import Asteroid
from constants import *

class AsteroidField(pygame.sprite.Sprite):
    # Define the 4 edges of the screen where asteroids can spawn
    # Each edge has a direction vector and a position function
    edges = [
        # Left edge - asteroids fly right
        [
            pygame.Vector2(1, 0),  # Direction: right
            lambda y: pygame.Vector2(-ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT),  # Position: left edge
        ],
        # Right edge - asteroids fly left
        [
            pygame.Vector2(-1, 0),  # Direction: left
            lambda x: pygame.Vector2(SCREEN_WIDTH + ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT),  # Position: right edge
        ],
        # Top edge - asteroids fly down
        [
            pygame.Vector2(0, 1),  # Direction: down
            lambda x: pygame.Vector2(x * SCREEN_WIDTH, -ASTEROID_MAX_RADIUS),  # Position: top edge
        ],
        # Bottom edge - asteroids fly up
        [
            pygame.Vector2(0, -1),  # Direction: up
            lambda x: pygame.Vector2(x * SCREEN_WIDTH, SCREEN_HEIGHT + ASTEROID_MAX_RADIUS),  # Position: bottom edge
        ],
    ]

    def __init__(self):
        # Initialize as a pygame sprite
        pygame.sprite.Sprite.__init__(self, self.containers)
        # Timer to track when to spawn the next asteroid
        self.spawn_timer = 0.0

    def spawn(self, radius, position, velocity):
        # Create a new asteroid with the given properties
        asteroid = Asteroid(position.x, position.y, radius)
        # Set its velocity (direction and speed)
        asteroid.velocity = velocity

    def update(self, dt):
        # Increment the spawn timer
        self.spawn_timer += dt
        
        # Check if it's time to spawn a new asteroid
        if self.spawn_timer > ASTEROID_SPAWN_RATE_SECONDS:
            # Reset the timer
            self.spawn_timer = 0

            # Choose a random edge to spawn from (top, bottom, left, or right)
            edge = random.choice(self.edges)
            
            # Random speed between 40 and 100 pixels per second
            speed = random.randint(40, 100)
            
            # Get the base direction from the edge and multiply by speed
            velocity = edge[0] * speed
            
            # Add some randomness to the direction (rotate ±30 degrees)
            velocity = velocity.rotate(random.randint(-30, 30))
            
            # Get a random position along the chosen edge
            position = edge[1](random.uniform(0, 1))
            
            # Random size (1, 2, or 3 times the minimum radius)
            kind = random.randint(1, ASTEROID_KINDS)
            
            # Spawn the asteroid
            self.spawn(ASTEROID_MIN_RADIUS * kind, position, velocity)