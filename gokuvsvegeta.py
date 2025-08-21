import pygame,pyautogui,sys
pygame.init()
WIDTH,HEIGHT=pyautogui.size()

screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Minion in the Chaos")

earth=pygame.image.load("earth.jpg")
earth=pygame.transform.scale(earth,(WIDTH,HEIGHT))

goku=pygame.image.load("goku.jpg")
goku=pygame.transform.scale(goku,(120,120))
gx,gy=WIDTH/4,HEIGHT/2

vegeta=pygame.image.load("vegeta.jpg")
vegeta=pygame.transform.scale(vegeta,(120,120))
vx,vy=3*WIDTH/4,HEIGHT/2

speed=10
running=True

while running:
    screen.blit(earth,(0,0))
    screen.blit(goku,(gx,gy))
    screen.blit(vegeta,(vx,vy))
    pygame.display.flip()

    for e in pygame.event.get():
        if e.type==pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys=pygame.key.get_pressed()

    if keys[pygame.K_UP]:
        gy-=speed
    if keys[pygame.K_DOWN]:
        gy+=speed
    if keys[pygame.K_LEFT]:
        gx-=speed
    if keys[pygame.K_RIGHT]:
        gx+=speed

    if keys[pygame.K_w]:
        vy-=speed
    if keys[pygame.K_s]:
        vy+=speed
    if keys[pygame.K_a]:
        vx-=speed
    if keys[pygame.K_d]:
        vx+=speed

    if keys[pygame.K_q]:
        vx-=speed
        vy-=speed
    if keys[pygame.K_e]:
        vx+=speed
        vy-=speed
    if keys[pygame.K_z]:
        vx-=speed
        vy+=speed
    if keys[pygame.K_x]:
        vx+=speed
        vy+=speed

    if gx<0 or gx>WIDTH-120 or gy<0 or gy>HEIGHT-120:
        running=False
    if vx<0 or vx>WIDTH-120 or vy<0 or vy>HEIGHT-120:
        running=False

print("game over")
