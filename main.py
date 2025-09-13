import pygame
import sys
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable,)
    Shot.containers = (updatable, drawable, shots)
    player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField(asteroids)
    
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        dt = clock.tick(60) / 1000 # Amount of seconds between each loop.
        updatable.update(dt)
        for asteroid in asteroids:
            if player.check_collisions(asteroid):
                print("Game over!")
                sys.exit()
            for shot in shots:
                if shot.check_collisions(asteroid):
                    shot.kill()
                    asteroid.split()

        # Draw/Render the screen
        screen.fill((0, 0, 0))
        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()
        
        #limit the framerate to 60 FPS
        

        """ Later, experiment with tick_busy_loop() in place
    of .tick(). Info on this can be found here: 
    https://www.pygame.org/docs/ref/time.html#pygame.time.Clock.tick_busy_loop"""
      

if __name__ == "__main__":
    main()
