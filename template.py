import pygame
import sys

screen=pygame.display.set_mode(size=(1700,1000))
pygame.display.set_caption('template')
apple=pygame.image.load('PyGame/Templates/app;y.png')
appl=pygame.transform.scale(apple, (100,100))
down=1
ax=0
def draw():
    screen.fill("light blue")
    screen.blit(appl,(800,ax))



while True:
    draw()
    ax=ax+down
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()