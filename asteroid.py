from constants import *
from circleshape import *
from logger import log_event
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.x = x
        self.y = y

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        ran_ang = random.uniform(20, 50)
        asteroid1_rot = self.velocity.rotate(ran_ang)
        asteroid2_rot = self.velocity.rotate(ran_ang * -1)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid1.velocity = asteroid1_rot * 1.2
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2.velocity = asteroid2_rot * 1.2
    def draw(self,screen):
        pygame.draw.circle(screen ,"white" ,self.position ,self.radius ,LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt