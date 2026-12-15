import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    #Console checks
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    #Game environnement configuration
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT)) #Window management
    clock = pygame.time.Clock() #Time Management
    dt = 0.0

    #Group organisation
    # Group Creation
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Group containers defining
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)

    #Player Creation
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    #Asteroid Creation
    asteroid = AsteroidField()

    while True: #Game loop
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        for sprite in updatable: #Updating
            sprite.update(dt)
        screen.fill("black")
        for sprite in drawable: #Drawing
            sprite.draw(screen)
        for asteroid in asteroids:
            if player.collides_with(asteroid): #Player dies if hit by a asteroid
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots: #Checking if asteroids get hit by shots
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot") #Destroying asteroids
                    shot.kill()
                    asteroid.split()

        pygame.display.flip()# screen refreshment
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
