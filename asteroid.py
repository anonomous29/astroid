from constants import *
from circleshape import *
from logger import *
import random
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius, LINE_WIDTH)
    def update(self,dt):
        self.position+=(self.velocity*dt)
    def split(self):
        self.kill()
        if ASTEROID_MIN_RADIUS>=self.radius:
            return
        log_event("asteroid_split")
        change_A = random.uniform(20,50)
        v1 = self.velocity.rotate(change_A)
        v2 = self.velocity.rotate(-change_A)
        new_r = self.radius - ASTEROID_MIN_RADIUS
        ast1 = Asteroid(self.position.x,self.position.y,new_r)
        ast1.velocity = v1 * 1.2
        ast2 = Asteroid(self.position.x,self.position.y,new_r)
        ast2.velocity = v2 * 1.2
