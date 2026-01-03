import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS
from logger import log_event


class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)
        # Log that a shot was created (required for boot.dev testing)
        log_event("shot_fired")

    def draw(self, screen):
        # Draw the shot as a small white circle
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        # Move the shot forward based on its velocity
        self.position += self.velocity * dt