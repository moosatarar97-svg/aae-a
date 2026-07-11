import pygame
import random
pygame.init()
screen = pygame.display.set_mode((300 ,400))
pygame.display.set_caption("Hello noobs")
bg_img = pygame.image.load("image.png")
bg_img = pygame.transform.scale(bg_img,(300,400))
font = pygame.font.SysFont("sans serif",55)
player = pygame.Rect(130,120,30,20)
enemy = pygame.Rect(random.randint(0,270),random.randint(0,380),30,20)
speed = 1
win = False
running = True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running = False
    if not win :
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x-=speed
        if keys[pygame.K_RIGHT]:
            player.x+=speed           
        if keys[pygame.K_UP]:
            player.y-=speed           
        if keys[pygame.K_DOWN]:
            player.y+=speed               
        if player.x<0:
            player.x=0
        if player.x>270:
            player.x=270
        if player.y<0:
            player.y=0
        if player.y>380:
            player.y=380

        if player.colliderect(enemy):
            win = True
    screen.blit(bg_img,(0,0))
    pygame.draw.rect(screen,(0,0,0),player)
    if not win :
        pygame.draw.rect(screen,(5,5,5),enemy)
    if win :
        text = font.render("YOU WIN",True,(0,0,0))
        screen.blit(text,(140,170))
    pygame.display.update()
pygame.quit()


