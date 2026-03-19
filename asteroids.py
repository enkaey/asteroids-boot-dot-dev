import pygame, random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        self.screen = screen
        pygame.draw.circle(self.screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        random_angle = random.uniform(20, 30) 
        #Generate a random angle after split between 20-30 degrees
        a_small_vel_1 = self.velocity.rotate(random_angle)
        a_small_vel_2 = self.velocity.rotate(-random_angle)
        a_small_radius = self.radius - ASTEROID_MIN_RADIUS
        new_small_asteroid_1 = Asteroid(self.position.x, self.position.y, a_small_radius)
        new_small_asteroid_2 = Asteroid(self.position.x, self.position.y, a_small_radius)

        #Make the smaller asteroids faster by 1.2 times after split
        new_small_asteroid_1.velocity = a_small_vel_1 * 1.2
        new_small_asteroid_2.velocity = a_small_vel_2 * 1.2

