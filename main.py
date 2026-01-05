import pygame
import random
pygame.init()

screenwidth= 600
screenheight=600
screen = pygame.display.set_mode((screenwidth,screenheight))


class Block(pygame.sprite.Sprite):
    def __init__(self,color,width,height):
        super().__init__()
        self.image= pygame.Surface([width,height])
        self.image.fill(color)
        self.rect= self.image.get_rect()
    
foodgroup =  pygame.sprite.Group()
allspritegroup = pygame.sprite.Group()


for i in range(50):
    food = Block('white', 20,10   )
    food.rect.x = random.randrange(screenwidth)
    food.rect.y = random.randrange(screenheight)
    foodgroup.add(food)
    allspritegroup.add(food)

fish = Block('red', 30,20)
fish.rect.x = 200
fish.rect.y = 200
allspritegroup.add(fish)







running = True
while running:
    screen.fill('sky blue')

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # get_pos will grab the current x and y cordinnates of the mouse movements
    pos = pygame.mouse.get_pos()
    fish.rect.x = pos[0]
    fish.rect.y = pos[1]
    allspritegroup.draw(screen)
    # if fish eats food then food will dissapear
    foodhitlist =  pygame.sprite.spritecollide(fish,foodgroup,True)   
    

    pygame.display.update()