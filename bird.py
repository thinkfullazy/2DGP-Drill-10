from pico2d import *

class Bird:
    image = None
    def __init__(self):
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
    frame = 0
    def draw(self):
        Bird.image.clip_draw(self.frame % 5*182, (2 - self.frame // 5) *166  , 182, 166, 400, 300)
    def update(self):
        self.frame = (self.frame +1) % 14

if __name__ == '__main__':
    open_canvas()
    bird = Bird()
    while True:
        clear_canvas()
        bird.update()
        bird.draw()
        update_canvas()
        delay(0.05)
    close_canvas()