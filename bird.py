from pico2d import *

import game_framework

TPA = 0.8 # Time Per Action
APT= 1.0 / TPA # Action Per Time
FPA = 14 # Frame Per Action
PIXEL_PER_METER = (10.0 / 0.3) # 10 pixel 30 cm 즉, 새의 크기는 너비 5.46m, 키 5.01m 거대 조류다
FLY_SPEED_KMPH = 150.0 # 시속 150km
FLY_SPEED_MPM = (FLY_SPEED_KMPH * 1000.0 / 60.0)
FLY_SPEED_MPS = (FLY_SPEED_MPM / 60.0)
FLY_SPEED_PPS = (FLY_SPEED_MPS * PIXEL_PER_METER)

class Bird:
    image = None
    def __init__(self, x=400, y=300):
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
        self.x = x
        self.y = y
        self.velocity = FLY_SPEED_PPS
        self.direction = 1
    frame = 0
    def draw(self):
        if self.direction == 1:
            self.image.clip_draw(int(self.frame) % 5*182, (2 - int(self.frame) // 5) *167, 182, 167, self.x, self.y)
        else:
            self.image.clip_composite_draw(int(self.frame) % 5*182, (2 - int(self.frame) // 5) *167  , 182, 167, 0, 'h', self.x, self.y, 182, 167)
    def update(self):
        self.frame = (self.frame + FPA * APT * game_framework.frame_time) % 14
        self.x += self.direction * self.velocity * game_framework.frame_time
        if self.x > 1600 - 91:
            self.direction = -1
        elif self.x < 91:
            self.direction = 1

