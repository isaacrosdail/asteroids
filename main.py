import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from shot import Shot


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # New clock obj
    dt = 0.0 # delta time
    clock = pygame.time.Clock()

    # Creating our groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Add Player class to both groups
    Player.containers = (updatable, drawable)

    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)

    Shot.containers = (shots, drawable, updatable)

    # Instantiate Player obj
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    player = Player(x, y)

    asteroidfield = AsteroidField()

    while True:   # main game loop
        log_state()
        # Processes pygame event queue?
        for event in pygame.event.get():
            if event.type == pygame.QUIT: # X-out?
                return
        screen.fill("black")

        # Pause game loop until 1/60th of a second has passed?
        delta_time_ms = clock.tick(60)
        dt = delta_time_ms / 1000        # convert ms to seconds

        # Render player:
        for d in drawable:
            d.draw(screen)
        updatable.update(dt)

        for a in asteroids:
            if a.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            # Check if asteroid collides with bullet
            for shot in shots:
                if a.collides_with(shot):
                    log_event("asteroid_shot")
                    a.split()
                    shot.kill()

        pygame.display.flip() # updates contents of the entire display; pushes "internal" display buffer
        # to actually be rendered/painted

if __name__ == "__main__":
    main()
