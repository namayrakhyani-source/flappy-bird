import pygame


WIDTH = 850
HEIGHT = 750

ground_x = 0
speed = 4

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption('Flappy Bird')

bg_img = pygame.image.load('assets/bg.png')
ground = pygame.image.load('assets/ground.png')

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
        #if flying = True
        flap_waiting = 5
        self.counter += 1
        if self.counter > flap_waiting:
            self.counter = 0
            self.index += 1
            if self.index >= len(self.images):
                self.index = 0
            self.image = self.images[self.index]
        
bird = Bird(80, 350)
bird_group = pygame.sprite.Group()
bird_group.add(bird)


while True:
    screen.blit(bg_img)
    screen.blit(ground, (ground_x,600))
    bird_group.draw(screen)
    bird_group.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit(0)

    #ground scroll
    ground_x -= speed
    if ground_x < -35:
        ground_x = 0

    pygame.display.update()

pygame.quit()