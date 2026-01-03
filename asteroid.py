import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        """
        Split this asteroid into two smaller asteroids.
        
        Large asteroids → 2 medium asteroids
        Medium asteroids → 2 small asteroids
        Small asteroids → just disappear
        
        The new asteroids move faster (1.2x) and in random directions.
        """
        # Step 1: Always kill this asteroid (it's being destroyed)
        self.kill()
        
        # Step 2: If this is a small asteroid, just return (no splitting)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        # Step 3: This is a large or medium asteroid, so split it into 2 smaller ones
        # Log the split event for boot.dev testing
        log_event("asteroid_split")
        
        # Generate a random angle between 20 and 50 degrees
        random_angle = random.uniform(20, 50)
        
        # Create two new velocity vectors by rotating the current velocity
        # One rotates clockwise (+angle), one counter-clockwise (-angle)
        velocity_1 = self.velocity.rotate(random_angle)
        velocity_2 = self.velocity.rotate(-random_angle)
        
        # Calculate the new smaller radius
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        
        # Create the first new asteroid at the current position
        asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        # Make it move faster (1.2x speed) in the new direction
        asteroid_1.velocity = velocity_1 * 1.2
        
        # Create the second new asteroid at the current position
        asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
        # Make it move faster (1.2x speed) in the opposite new direction
        asteroid_2.velocity = velocity_2 * 1.2