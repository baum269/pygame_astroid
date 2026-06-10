import pygame
from constants import *
from logger import log_state,log_event
from player import *
from asteroid import *
from asteroidfield import *
import sys

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    gametime = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    AsteroidF = AsteroidField()
    Shot.containers = (shots, updatable, drawable)
    
    player = Player(x = SCREEN_WIDTH / 2,y = SCREEN_HEIGHT / 2)
    #print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    #print(f"Screen width: {SCREEN_WIDTH}")
    #print(f"Screen height: {SCREEN_HEIGHT}")
    while(True):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        screen.fill("black")  
          
        updatable.update(dt)
        for d in drawable:
            d.draw(screen)
            
        for a in asteroids:
            if a.collides_with(player) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
                
        for a in asteroids:
            for s in shots:
                if a.collides_with(s) == True:
                    log_event("asteroid_shot")
                    a.split()
                    s.kill()
        
        dt = gametime.tick(60) / 1000
        #print(dt)
        log_state()
        pygame.display.flip()
    
    

if __name__ == "__main__":
    main()
