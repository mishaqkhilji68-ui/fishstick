import pygame
import random
import math
pygame.init()
screen=pygame.display.set_mode((800,500))
pygame.display.set_caption("space invader")
background=pygame.image.load("background.png")
playerimg=pygame.image.load("player.png")
enemy=pygame.image.load("enemy.png")
enemy=pygame.image.load("enemy.png")
enemy=pygame.image.load("enemy.png")
enemy=pygame.image.load("enemy.png")
enemy=pygame.image.load("enemy.png")
enemy=pygame.image.load("enemy.png")
enemy=pygame.image.load("enemy.png")
bullet=pygame.image.load("bullet.png")
playerx=370
playery=380
p_move=0
enemyX=random.randint(0,736)
enemyY=random.randint(50,150)
e_move=4
bulletx=0
bullety=380
b_move=10
b_state="READY"
score=0
font=pygame.font.Font(None,32)
def enemy1(x,y):
    screen.blit(enemy,(x,y))
def player(x,y):
    screen.blit(playerimg,(x,y))
def show_score():
    text=font.render("score:"+str(score),True,(0,0,0))
    screen.blit(text,(10,10))
def fire_bullet(x,y):
    global b_state
    b_state="fire"
    screen.blit(bullet,(x+16,y+10))
def collision(x1,x2,y1,y2):
    distance=math.sqrt((x1-x2)**2+(y1-y2)**2)
    return distance < 27
running=True
while running:
    screen.fill((0,0,0))
    screen.blit(background,(0,0))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                p_move=-5
            if event.key==pygame.K_RIGHT:
                p_move=5
            if event.key==pygame.K_SPACE and b_state=="READY":
                bulletx=playerx
                fire_bullet(bulletx,bullety)
        if event.type==pygame.KEYUP:
            p_move=0
    playerx+=p_move
    if playerx<=0:
        playerx=0
    if playerx>=736:
        playerx=736
    enemyX+=e_move
    if enemyX<=0 or enemyX>=736:
        e_move*=-1
        enemyY+=40
    if collision(enemyX,enemyY,bulletx,bullety):
        bullety=380
        b_state="READY"
        score=score+1
        enemyX=random.randint(0,736)
        enemyY=random.randint(50,150)
    enemy1(enemyX,enemyY)
    if b_state=="fire":
        fire_bullet(bulletx,bullety)
        bullety-=b_move
    if bullety<=0:
        bullety=380
        b_state="READY"
    player(playerx,playery)
    show_score()
    pygame.display.update()
