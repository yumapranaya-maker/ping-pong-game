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

    def update_right(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_DOWN] and self.rect.bottom < window_height:
            self.rect.y += self.speed
        if keys_pressed[K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed
    def update_left(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_w] and self.rect.bottom < window_height:
            self.rect.y += self.speed
        if keys_pressed[K_s] and self.rect.y > 0:
            self.rect.y -= self.speed

class BallSprite(GameSprite):

    direction_x = 1
    direction_y = 1

    def __init__(self, imagePath, width, height, x, y, speed,):
        super().__init__(imagePath, width, height, x, y)
        self.speed = speed

    def update(self):
        self.rect.x += self.direction_x * self.speed
        self.rect.y += self.direction_y * self.speed
        
        if self.rect.y <= 0 or self.rect.bottom >= window_height:
            self.direction_y *= -1


Player_right = PlayerRacket('racket.png', 25, 65, window_width - 50, window_height//2, 10)
Player_left= PlayerRacket('racket.png', 25, 65, 25, window_height//2, 10)

ball = BallSprite('tenis_ball.png', 25, 25, window_width//2, window_height//2, 12)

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
    
    if playing:
        window.fill((209, 255, 251))

        Player_left.reset()
        Player_left.update_left()

        Player_right.reset()
        Player_right.update_right()

        ball.reset()
        ball.update()

        if sprite.collide_rect(Player_left, ball) or sprite.collide_rect(Player_right, ball):
            ball.direction_x *= -1

        #right player win
        if ball.rect.x <= 0:
            end_text = fontBannerstyle.render('Player Right Win !', 1, (0, 255, 0))
            window.blit(end_text, (window_width/3.5, window_height//2))
            playing = False

        #left player win
        if ball.rect.x >= window_width:
            end_text = fontBannerstyle.render('Player left Win !', 1, (0, 255, 0))
            window.blit(end_text, (window_width/3.5, window_height//2))
            playing = False


    display.update()
    clock.tick(FPS)