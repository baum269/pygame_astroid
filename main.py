import pygame
from constants import *
from logger import log_state
from player import *

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    gametime = pygame.time.Clock()
    dt = 0
    player = Player(x = SCREEN_WIDTH / 2,y = SCREEN_HEIGHT / 2)
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    while(True):
        for event in pygame.event.get():
             if event.type == pygame.QUIT:
                return
            
        player.update(dt)
        
        
        screen.fill("black")
        player.draw(screen)
        player.update(dt)
        
        
        
        
        dt = gametime.tick(60) / 1000
        print(dt)
        log_state()
        pygame.display.flip()
    
    

if __name__ == "__main__":
    main()
