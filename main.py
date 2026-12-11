import pygame
from constants import (
    ASTEROID_MIN_RADIUS,
    ASTEROID_POINTS,
    PLAYER_LIVES,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
)
from player import Player
from asteroid import Asteroid
from shot import Shot
from logger import log_state, log_event
from asteroidfield import AsteroidField

VERSION = pygame.version.ver


def draw_hud(screen, font, score, lives):
    score_surface = font.render(f"Score: {score}", True, "white")
    screen.blit(score_surface, (10, 10))

    lives_surface = font.render(f"Lives: {lives}", True, "white")
    screen.blit(
        lives_surface,
        (SCREEN_WIDTH - lives_surface.get_width() - 10, 10),
    )


def draw_game_over(screen, title_font, font, score):
    cx = SCREEN_WIDTH / 2
    cy = SCREEN_HEIGHT / 2

    title = title_font.render("GAME OVER", True, "white")
    screen.blit(title, title.get_rect(center=(cx, cy - 50)))

    final_score = font.render(f"Final score: {score}", True, "white")
    screen.blit(final_score, final_score.get_rect(center=(cx, cy + 20)))

    prompt = font.render("Press R to restart or Esc to quit", True, "white")
    screen.blit(prompt, prompt.get_rect(center=(cx, cy + 70)))


def main():
    print(f"Starting Asteroids with pygame version: {VERSION}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")
    clock = pygame.time.Clock()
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

    font = pygame.font.Font(None, 36)
    title_font = pygame.font.Font(None, 72)

    def new_game():
        # Clear every sprite from the previous game
        for group in (updatable, drawable, asteroids, shots):
            group.empty()
        return Player(x, y), AsteroidField()

    player, field = new_game()
    score = 0
    lives = PLAYER_LIVES
    state = "playing"

    while True:
        log_state()
        dt = clock.tick(60)/1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    return
                if state == "game_over" and event.key == pygame.K_r:
                    player, field = new_game()
                    score = 0
                    lives = PLAYER_LIVES
                    state = "playing"

        screen.fill("black")

        if state == "playing":
            updatable.update(dt)

            # 1st collition check
            for ast in asteroids:
                if ast.collide_with(player) and player.invincibility <= 0:
                    lives -= 1
                    log_event("player_hit", lives=lives)
                    if lives <= 0:
                        log_event("game_over", score=score)
                        state = "game_over"
                    else:
                        player.respawn(x, y)
                    break

            # 2nd collition check
            for ast in asteroids:
                for shot in shots:
                    if shot.collide_with(ast):
                        kind = int(ast.radius // ASTEROID_MIN_RADIUS)
                        score += ASTEROID_POINTS.get(kind, 0)
                        log_event("asteroid_shot", score=score)
                        ast.split()
                        shot.kill()

        for obj in drawable:
            obj.draw(screen)

        draw_hud(screen, font, score, lives)
        if state == "game_over":
            draw_game_over(screen, title_font, font, score)

        pygame.display.flip()
        # print(dt)

if __name__ == "__main__":
    main()
