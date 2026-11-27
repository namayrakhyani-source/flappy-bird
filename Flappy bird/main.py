import pygame
import random

pygame.init()
clock = pygame.time.Clock()

WIDTH = 850
HEIGHT = 750


ground_x = 0
speed = 4

game_over = False
flying = False

pipe_gap = 150
pipe_frequency = 1500
last_pipe = pygame.time.get_ticks() - pipe_frequency

score = 0
pipe_pass = False

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption('Flappy Bird')

bg_img = pygame.image.load('assets/bg.png')
ground = pygame.image.load('assets/ground.png')

text_font = pygame.font.SysFont("applesdgothicneo", 40)
winning_font = pygame.font.SysFont("charter", 55)

def display_text(text, font, color, x, y):
    text_to_display = font.render(text, True, color)
    screen.blit(text_to_display, (x, y))
    

class Pipe(pygame.sprite.Sprite):
    def __init__(self, x, y, position):
        super().__init__()
        self.image = pygame.image.load('assets/pipe.png')
        self.rect = self.image.get_rect()
        if position == 1:
            self.image = pygame.transform.flip(self.image, False, True)
            self.rect.bottomleft = [x, y-int(pipe_gap / 2)]
        else:
            self.rect.topleft = [x, y+int(pipe_gap / 2)]

    def update(self):
        self.rect.x -= speed
        if self.rect.right < 0:
            self.kill()
        


class Bird(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.bird1 = pygame.image.load('assets/bird1.png')
        self.bird2 = pygame.image.load('assets/bird2.png')
        self.bird3 = pygame.image.load('assets/bird3.png')
        self.images = [self.bird1, self.bird2, self.bird3]
        self.image = self.images[0]
        self.rect = self.image.get_rect(center = (x, y))
        self.index = 0
        self.counter = 0
        self.clicked = False
        self.velocity = 0

    def update(self):
        if flying == True:
            #Applying gravity to the bird
            self.velocity += 0.5
            if self.velocity > 8:
                self.velocity = 8
            if self.rect.bottom < 600:
                self.rect.y += int(self.velocity)
            
        if game_over == False:
            # Bird flapping
            flap_waiting = 5
            self.counter += 1
            if self.counter > flap_waiting:
                self.counter = 0
                self.index += 1
                if self.index >= len(self.images):
                    self.index = 0
                self.image = self.images[self.index]

            #Making the bird jump on mouse click
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                self.velocity  = -10
            if pygame.mouse.get_pressed()[0] == 0:
                self.clicked = False

            self.image = pygame.transform.rotate(self.images[self.index], self.velocity * -2)

        else:
            self.image = pygame.transform.rotate(self.images[self.index], -90)
        
bird = Bird(80, 350)
bird_group = pygame.sprite.Group()
bird_group.add(bird)

pipe_group = pygame.sprite.Group()


while True:
    clock.tick(60)
    screen.blit(bg_img, (0,0))
    pipe_group.draw(screen) 
    bird_group.draw(screen)
    bird_group.update()
    screen.blit(ground, (ground_x,600))
    display_text(str(score), text_font, 'black', 20, 20)
    

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit(0)
        if event.type == pygame.MOUSEBUTTONDOWN and flying == False and game_over == False:
            flying = True

    #game_over if bird touches ground
    if bird.rect.bottom >= 600:
        game_over = False
        flying = False

    if bird.rect.top < 0 or pygame.sprite.groupcollide(bird_group, pipe_group, False, False):
        game_over = True
        

    #updating score
    if len(pipe_group) > 0:
        if bird_group.sprites()[0].rect.left > pipe_group.sprites()[0].rect.left \
            and bird_group.sprites()[0].rect.right < pipe_group.sprites()[0].rect.right and pipe_pass == False:
            pipe_pass = True
        
        if pipe_pass == True:
            if bird_group.sprites()[0].rect.left > pipe_group.sprites()[0].rect.right:
                score += 1
                pipe_pass = False
            
    if flying == True and game_over == False:
        #ground scroll
        ground_x -= speed
        if ground_x < -35:
            ground_x = 0

        #Generate pipes
        time_now = pygame.time.get_ticks()
        if time_now - last_pipe > pipe_frequency:
            pipe_height = random.randint(-100, 100)
            bottom_pipe = Pipe(WIDTH, HEIGHT//2 + pipe_height, -1)
            top_pipe = Pipe(WIDTH, HEIGHT//2 + pipe_height, 1)
            pipe_group.add(bottom_pipe)
            pipe_group.add(top_pipe)
            last_pipe = time_now
        pipe_group.update() 

    if game_over == True:
        screen.fill('black')
        display_text(f"Game Over, your score was:{str(score)}", winning_font, 'white', 50, 300)

    pygame.display.update()

pygame.quit()
