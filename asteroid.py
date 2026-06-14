from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self,x:float,y:float,radius:float) -> None:
        super().__init__(x,y,radius)

    def draw(self,surface):
        pygame.draw.circle(surface,"white",self.position,self.radius,LINE_WIDTH)

    def update(self,dt):
        self.position=self.position+(self.velocity*dt)
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            rand_angle=random.uniform(20,50)
            angle1=self.velocity.rotate(rand_angle)
            angle2=self.velocity.rotate(-rand_angle)
            new_radius=self.radius-ASTEROID_MIN_RADIUS
            asteroid1=Asteroid(self.position.x,self.position.y,new_radius)
            asteroid1.velocity=(angle1*1.2)
            asteroid2=Asteroid(self.position.x,self.position.y,new_radius)
            asteroid2.velocity=(angle2*1.2)