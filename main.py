from random import randint
from pygame import *
window_width = 1000
window_height = 500
window = display.set_mode((window_width, window_height))
display.set_caption('Ping Pong Game!')

class GameSprite(sprite.Sprite):
    def __init__(self, imagePath, width, height, x, y):
        super().__init__()

        self.width = width
        self.height = height
        self.image = transform.scale(
            image.load(imagePath), (width, height)
        )

        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class PlayerRacket(GameSprite):
    def __init__(self, imagePath, width, height, x, y, speed,):
        super().__init__(imagePath, width, height, x, y)
        self.speed = speed

    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_d] and self.rect.x < window_width - self.width:
            self.rect.x += self.speed
        if keys_pressed[K_a] and self.rect.x > 0:
            self.rect.x -= self.speed

font.init()
fontstyle = font.SysFont('Arial', 20)
fontBannerstyle = font.SysFont('Arial', 70)

clock = time.Clock()
FPS = 40
reload_timer = 0

#gameloop
playing = True
run = True
while run:

    #Quit Even
    for e in event.get():
        if e.type == QUIT:
            run = False

    display.update()
    clock.tick(FPS)