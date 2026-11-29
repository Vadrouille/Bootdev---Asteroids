import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player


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
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)

    #Player Creation
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    while True: #Game loop
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        for sprite in updatable: #Updating
            sprite.update(dt)
        screen.fill("black")
        for sprite in drawable: #Drawin
            sprite.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
