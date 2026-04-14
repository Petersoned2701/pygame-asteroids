import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=2)
        return
    
    def update(self, dt):
        self.position += self.velocity * dt
        return
    
    def split(self):
        
        self.kill()
        
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            split_angle = random.uniform(20, 50)
            child_radius = self.radius = ASTEROID_MIN_RADIUS

            child_1_vector = self.velocity.rotate(split_angle)
            child_2_vector = self.velocity.rotate(-split_angle)

            child_1 = Asteroid(self.position.x, self.position.y, child_radius)
            child_2 = Asteroid(self.position.x, self.position.y, child_radius)

            child_1.velocity = child_1_vector * 1.2
            child_2.velocity = child_2_vector * 1.2
            return
