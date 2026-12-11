from constants import *
from circleshape import CircleShape
import pygame
from shot import Shot

class Player(CircleShape):
    def __init__(self,x,y):
        super().__init__(x,y,PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0
        self.invincibility = 0.0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        # Blink while invincible after a respawn
        if self.invincibility > 0 and int(self.invincibility * 12) % 2 == 0:
            return
        pygame.draw.polygon(screen,'white',self.triangle(), LINE_WIDTH)

    def rotate(self,dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        if self.invincibility > 0:
            self.invincibility = max(0.0, self.invincibility - dt)

        keys = pygame.key.get_pressed()
        if self.cooldown > 0:
            self.cooldown -= dt

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)

        if keys[pygame.K_SPACE]:
            if self.cooldown > 0 :
                return
            else:
                self.cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
            self.shoot()
        

    def respawn(self, x, y):
        self.position.update(x, y)
        self.velocity.update(0, 0)
        self.rotation = 0
        self.cooldown = 0
        self.invincibility = PLAYER_INVINCIBILITY_SECONDS

    def move(self,dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        shot = Shot(self.position.x,self.position.y)
        shot_vector = pygame.Vector2(0,1)
        rotated_shot_vector = shot_vector.rotate(self.rotation)
        rotated_shot_vector_with_speed = rotated_shot_vector*PLAYER_SHOOT_SPEED
        shot.velocity = rotated_shot_vector_with_speed

        
