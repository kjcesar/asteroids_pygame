import pygame
import constants
from circleshape import CircleShape
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen,'white',self.position,self.radius,constants.LINE_WIDTH)

    def update(self,dt):
        self.position += self.velocity*dt

    def split(self):
        self.kill()
        if self.radius <=constants.ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20,50)
            vector = self.velocity
            vector1 = vector.rotate(angle)
            vector2 = vector.rotate(-angle)
            new_radius=self.radius - constants.ASTEROID_MIN_RADIUS
            ast1= Asteroid(self.position.x,self.position.y, new_radius)
            ast2= Asteroid(self.position.x,self.position.y, new_radius)
            ast1.velocity = vector1 * 1.2
            ast2.velocity = vector2 * 1.2

