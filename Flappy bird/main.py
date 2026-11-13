import pygame


WIDTH = 850
HEIGHT = 750

ground_x = 0
speed = 4
game_over = False
flying = False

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


while True:
    screen.blit(bg_img, (0,0))
    screen.blit(ground, (ground_x,600))
    bird_group.draw(screen)
    bird_group.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit(0)
        if event.type == pygame.MOUSEBUTTONDOWN and flying == False and game_over == False:
            flying = True

    #game_over if bird touches ground
    if bird.rect.bottom >= 600:
        game_over = False
        flying = False

    if flying == True and game_over == False:
        #ground scroll
        ground_x -= speed
        if ground_x < -35:
            ground_x = 0

    pygame.display.update()

pygame.quit()
