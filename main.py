import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from shot import Shot
from logger import log_state, log_event
from asteroidfield import AsteroidField
import sys

VERSION = pygame.version.ver
def main():
    print(f"Starting Asteroids with pygame version: {VERSION}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers=(updatable, drawable)
    Asteroid.containers =(asteroids,updatable,drawable)
    AsteroidField.containers=(updatable)
    Shot.containers =(drawable, updatable,shots)
    

    player = Player(x,y)
    my_field = AsteroidField()
    while True:
        log_state()
        dt = clock.tick(60)/1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        updatable.update(dt)

        # 1st collition check

        for ast in asteroids:
            if ast.collide_with(player):
                log_event("player_hit")
                print("Game Over")
                sys.exit()

        # 2nd collition check
        for ast in asteroids:
            for shot in shots:
                if shot.collide_with(ast):
                    log_event("asteroid_shot")
                    ast.split()
                    shot.kill()

        for obj in drawable:
            obj.draw(screen)


        pygame.display.flip()
        # print(dt)

if __name__ == "__main__":
    main()
