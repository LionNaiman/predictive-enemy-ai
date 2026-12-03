import pygame


class Bullet:
    BULLET_SPEED = 300
    BULLET_RADIUS = 5
    BULLET_COLOR = (255, 255, 0)
    
    def __init__(self, position, direction):
        self.position = pygame.math.Vector2(position)
        self.direction = pygame.math.Vector2(direction)
        if self.direction.length_squared() > 0:
            self.direction = self.direction.normalize()

    def update(self, dt):
        self.position += self.direction * self.BULLET_SPEED * dt

    def draw(self, screen):
        pygame.draw.circle(screen, self.BULLET_COLOR, self.position, self.BULLET_RADIUS)

    def is_out_of_bounds(self, width, height):
        return (
            self.position.x < -self.BULLET_RADIUS #we check if the bullet's position is outside the screen boundaries, considering its radius. If it is, we return True, indicating that the bullet is out of bounds. Otherwise, we return False.
            or self.position.x > width + self.BULLET_RADIUS
            or self.position.y < -self.BULLET_RADIUS
            or self.position.y > height + self.BULLET_RADIUS
        )
        
    def collides_with_rect(self, rect):
        closest_x = max(rect.left, min(self.position.x, rect.right))
        closest_y = max(rect.top, min(self.position.y, rect.bottom))
        distance_squared = (self.position.x - closest_x) ** 2 + (self.position.y - closest_y) ** 2
        return distance_squared <= self.BULLET_RADIUS ** 2
