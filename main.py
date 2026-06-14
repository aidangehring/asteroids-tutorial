import pygame
from constants import SCREEN_HEIGHT,SCREEN_WIDTH, PLAYER_RADIUS,LINE_WIDTH
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from logger import log_event
import sys



def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock=pygame.time.Clock()
    dt=0.0
    asteroids_shot=0
    updatable= pygame.sprite.Group()
    drawable= pygame.sprite.Group()
    asteroids= pygame.sprite.Group()
    shots=pygame.sprite.Group()


    Player.containers=(updatable,drawable)
    Asteroid.containers=(asteroids,updatable,drawable)
    AsteroidField.containers=(updatable,)  
    Shot.containers=(shots,updatable,drawable)  
    player=Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    AsteroidField()
 




    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        dt=clock.tick(60)/1000
        for item in updatable:
            item.update(dt)
        for a in asteroids:
            if a.collides_with(player):
                log_event("player_hit")
                print("Game Over!")
                print(f"{asteroids_shot} asteroids killed!")
                sys.exit()
        for a in asteroids:
            for s in shots:
                if s.collides_with(a):
                    log_event("asteroid_shot")
                    a.split()
                    s.kill()
                    asteroids_shot+=1 
        for item in drawable:
            item.draw(screen)        
       


        pygame.display.flip()






if __name__ == "__main__":
    main()
