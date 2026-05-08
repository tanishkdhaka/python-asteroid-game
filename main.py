from constants import SCREEN_HEIGHT, SCREEN_WIDTH 
from logger import log_state,log_event
import pygame
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys
from shot import Shot
def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock =pygame.time.Clock()
    dt=0
    asteroids= pygame.sprite.Group()
    updatable =pygame.sprite.Group()
    drawable =pygame.sprite.Group()
    Player.containers = (updatable ,drawable)
    Asteroid.containers = (asteroids, updatable,drawable)
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = updatable

    player = Player(SCREEN_WIDTH/2 , SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()
    
    print(f"Starting Asteroids with pygame version: 2.6.1 Screen width: {SCREEN_WIDTH} Screen height: {SCREEN_HEIGHT}")
    while True :        
        log_state()
        screen.fill("black")

        dt=clock.tick(60)/1000
        updatable.update(dt)
        for ast in asteroids:
            for shot in shots:
               if shot.collides_with(ast) :
                   log_event("asteroid_shot")
                   shot.kill()
                   ast.split()
            if ast.collides_with(player):
                log_event("player_hit")
                print("Game over")
                sys.exit()
           
        for d in drawable:
            d.draw(screen)
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
    


if __name__ == "__main__":
    main()
