import pygame
import random
pygame.init()
screen=pygame.display.set_mode((400, 400))
#player size
player_height=50
player_width=15
#player position
player_x=0
player_y=0
ball_size=20
ball_x=200
ball_y=200
speed_x=-0.05
speed_y=0.05
comp_height=50
comp_width=15
comp_x=385
comp_y=0
player_point=0
comp_point=0
pygame.font.init()
font=pygame.font.SysFont("Arial",30)

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
           exit() 
        #detect key press  
    allkeys=pygame.key.get_pressed()
    if allkeys[pygame.K_UP]:
        player_y-=0.25
    if allkeys[pygame.K_DOWN]:
        player_y+=0.25
    if player_y>400:
        player_y=0
    if player_y<0:
        player_y=400
    ball_x+=speed_x    
    ball_y+=speed_y
    if ball_y>=400:
        speed_y=-speed_y
    if ball_y<=0:
        speed_y=-speed_y  
    if ball_x<0:
        comp_point+=1
        ball_x=200    
    if ball_x>400:
        ball_x=200
        player_point+=1
        #computer movement
    if ball_y>comp_y:
        comp_y+=random.randint(5,3)
    if ball_y<comp_y:
        comp_y-=random.randint(5,3)
    if comp_y>400:
        comp_y=0
    if comp_y<0:
        comp_y=400

    player_text=font.render(str(player_point),True,(255,0,0))  
    comp_text=font.render(str(comp_point),True,(255,0,0))  
    screen.fill(color=(0,0,0))
    screen.blit(player_text,(200,0))
    screen.blit(comp_text,(220,0))
    player_rectangle=pygame.Rect(player_x,player_y,player_width,player_height)
    ball_rectangle=pygame.Rect(ball_x,ball_y,ball_size,ball_size)
    pygame.draw.rect(screen,(250, 247, 247),rect=player_rectangle)
    pygame.draw.rect(screen,(250, 247, 247),rect=ball_rectangle)
    comp_rectangle=pygame.Rect(comp_x,comp_y,comp_width,comp_height)
    pygame.draw.rect(screen,(250, 247, 247),rect=comp_rectangle)
    if player_rectangle.colliderect(ball_rectangle):
        speed_x=-speed_x
    if comp_rectangle.colliderect(ball_rectangle):
        speed_x=-speed_x
    pygame.display.flip()