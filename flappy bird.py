import pygame
import math
import random
from buttons import *


pygame.init()

screen = pygame.display.set_mode((450,700))
pygame.display.set_caption("Flappy Bird")

img = pygame.image.load("img/ground.png")
ground = pygame.transform.scale(img,(450,150))
ground_width = ground.get_width()
scroll_ground = 0
tiles_ground = math.ceil(450/ground_width) + 1

img = pygame.image.load("img/bg.png")
bg = pygame.transform.scale(img,(450,700))
bg_width = ground.get_width()
scroll_bg = 0
tiles_bg = math.ceil(450/bg_width) + 1
pip_gap = 300

pipe_freqeunce = 1500
last_pipe = pygame.time.get_ticks() - pipe_freqeunce

img = pygame.image.load("img/restart.png")
restart = Button(175,300,img,1)


     


clock = pygame.time.Clock()

class Bird(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.imgs = []
        self.index = 0
        for num in range(1,4):
            img = pygame.image.load(f"img/bird{num}.png")
            self.imgs.append(img)
        self.image = self.imgs[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [x,y]
        self.counter = 0
        self.velocity = 0
        self.clicked = False 
        self.game_over = False

 
    def update(self):
        self.velocity += 0.5
        if self.velocity > 8:
            self.velocity = 8
        if self.rect.y < 520:
            self.rect.y += int(self.velocity)
            self.game_over = True

        self.counter += 1
        flappy_count = 5
        if self.counter > flappy_count:
            self.counter = 0
            self.index += 1

        if pygame.mouse.get_pressed()[0] ==  1 and self.clicked == False:
            self.clicked = True
            self.velocity = -10
        if pygame.mouse.get_pressed()[0] ==  0:
            self.clicked = False


        if self.index >= len(self.imgs):
            self.index = 0
        self.image = self.imgs[self.index]

class Pipe(pygame.sprite.Sprite):
    def __init__(self,x,y,position):
        super().__init__()
        self.img = pygame.image.load("img/pipe.png")
        self.image = pygame.transform.scale(self.img,(78,560))
        self.rect = self.img.get_rect()
        self.speed = 3

        if position == 1:
            self.image = pygame.transform.flip(self.image,False,True)
            self.rect.bottomleft = [x,y - pip_gap]

        if position == -1:
            self.rect.topleft = [x,y - pip_gap/2]

    def update(self):
        self.rect.x -= self.speed
        if self.rect.right < 0:
            self.kill()
         

players = pygame.sprite.Group()
player = Bird(225,225)
players.add(player)
is_reset_game = False

pipes = pygame.sprite.Group()
def reset_game():
     pipes.empty()
     player.rect.x = 225
     player.rect.y = 225



while True:
    clock.tick(60)
    screen.fill((0,0,0))


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

   
    time_now = pygame.time.get_ticks()
    if time_now - last_pipe > pipe_freqeunce:
            pip_height = random.randint(100,300)   
            pipe_top = Pipe(450,int(700/2) + pip_height,1)
            pipe_bottom = Pipe(450,int(700/2) + pip_height,-1)
            pipes.add(pipe_top)
            pipes.add(pipe_bottom)
            last_pipe = time_now

    for x in range(0,tiles_bg):
        screen.blit(bg,(x * bg_width + scroll_bg,0))

    if abs(scroll_bg) > 450:
            scroll_bg = 0 

    scroll_bg -= 2

    if pygame.sprite.groupcollide(players,pipes,False,False):
        player.velocity = 0
        player.game_over = True
        is_reset_game = False

    for x in range(0,tiles_ground):
            screen.blit(ground,(x * ground_width + scroll_ground,550))

    if abs(scroll_ground) > 450:
        scroll_ground = 0 

    scroll_ground -= 2

    pipes.draw(screen)
    pipes.update()
    players.draw(screen)
    players.update()


    if is_reset_game == False:
        if player.game_over == True:
            pipe_bottom.speed = 0
            pipe_top.speed = 0
            player.index = 0
            if restart.draw(screen):
                score = reset_game()
                is_reset_game = True


    

    pygame.display.update()