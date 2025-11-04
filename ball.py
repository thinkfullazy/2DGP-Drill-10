from pico2d import *
import game_world
import game_framework
PIXEL_PER_METER = 10.0 / 0.3  # 10 pixel 30 cm
GRAVITY = 9.8
class Ball:
    image = None

    def __init__(self, x = 400, y = 300, throw_velocity = 10, throw_angle = 75):
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')
        self.x, self.y = x, y
        self.xv, self.yv = throw_velocity * math.cos(math.radians(throw_angle)), abs(throw_velocity * math.sin(math.radians(throw_angle)))


    def draw(self):
        self.image.draw(self.x, self.y)

    def update(self):
        self.yv -= GRAVITY * game_framework.frame_time
        self.x += self.xv * game_framework.frame_time * PIXEL_PER_METER
        self.y += self.yv * game_framework.frame_time * PIXEL_PER_METER
        if self.y < 60:
            game_world.remove_object(self)
        if self.x < 25 or self.x > 1600 - 25:
            game_world.remove_object(self)

