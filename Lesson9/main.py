import pygame

pygame.init()

WIDTH = 700
HEIGHT = 500
WIN = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Zombies")

class Zombie(pygame.sprite.Sprite):
    def __init__(self):
        # gets the attributes of sprite class
        super().__init__()
        self.image = pygame.image.load('zombie.png')
        self.image = pygame.transform.scale(self.image, (180,200))
        self.rect = self.image.get_rect()

    def update(self,pressed_keys):
        if (pressed_keys[pygame.K_UP]):
            self.rect.move_ip(0,-5)
        if (pressed_keys[pygame.K_DOWN]):
            self.rect.move_ip(0,5)
        if (pressed_keys[pygame.K_LEFT]):
            self.rect.move_ip(-5,0)
        if (pressed_keys[pygame.K_RIGHT]):
            self.rect.move_ip(5,0)
        
        if self.rect.left < 0:
            self.rect.left = 0

        if self.rect.right > WIDTH:
            self.rect.right = WIDTH
        
        if self.rect.top < 0:
            self.rect.top = 0

        if self.rect.bottom > HEIGHT:
            self.rect.bottom = HEIGHT

zombies = pygame.sprite.Group() #creates group

def startgame():
    zombie = Zombie()
    zombies.add(zombie) #adds object to group

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
    
        pressed_keys = pygame.key.get_pressed()
        zombie.update(pressed_keys)
        background_image = pygame.image.load('background.jpg')
        background = pygame.transform.scale(background_image, (WIDTH, HEIGHT))
        WIN.blit(background, (0,0))
        zombies.draw(WIN) #draws what has been added to the group
        pygame.display.update()

startgame()
