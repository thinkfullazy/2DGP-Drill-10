from pico2d import *

import game_framework

TPA = 0.8 # Time Per Action
APT= 1.0 / TPA # Action Per Time
FPA = 14 # Frame Per Action


class Bird:
    image = None
    def __init__(self):
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
    frame = 0
    def draw(self):
        Bird.image.clip_draw(int(self.frame) % 5*182, (2 - int(self.frame) // 5) *167  , 182, 167, 400, 300)
    def update(self):
        self.frame = (self.frame + FPA * APT * game_framework.frame_time) % 14

