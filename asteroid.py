import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "White", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self) -> None :
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS: # We get rid of the asteroid if it's a small one
            return
        log_event("asteroid_split")

        new_angle = random.uniform(20,50) # Calculation of the new angle, directions and radius
        new_ast_one_direction = self.velocity.rotate(new_angle)
        new_ast_two_direction = self.velocity.rotate(-new_angle)
        new_ast_radius = self.radius - ASTEROID_MIN_RADIUS

        # Creation of the two new and smaller asteroids
        new_ast_one = Asteroid(self.position[0], self.position[1], new_ast_radius)
        new_ast_one.velocity = new_ast_one_direction * 1.2

        new_ast_two = Asteroid(self.position[0], self.position[1], new_ast_radius)
        new_ast_two.velocity = new_ast_two_direction * 1.2
