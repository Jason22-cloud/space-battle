import pygame,pyautogui,random
pygame.init()
WIDTH,HEIGHT=pyautogui.size()

warzone=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("war of humanity")
sw,sh=WIDTH/16,HEIGHT/9
bg=pygame.transform.scale(pygame.image.load("spacebg.jpg"),(WIDTH,HEIGHT))
sp1=pygame.transform.scale(pygame.image.load("protector.png"),(sw,sh))
sp1=pygame.transform.rotate(sp1,90)
sp2=pygame.transform.rotate(pygame.transform.scale(pygame.image.load("invader.png"),(sw,sh)),-90)

while 1:
    warzone.blit(bg,(0,0))
    warzone.blit(sp1,(100,HEIGHT/2))
    warzone.blit(sp2,(WIDTH-100,HEIGHT/2))
    pygame.display.update()