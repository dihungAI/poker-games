import pygame

def draw_button(screen,font,x,y,w,h,text,color):

    pygame.draw.rect(screen,color,(x,y,w,h),border_radius=12)
    pygame.draw.rect(screen,(40,40,40),(x,y,w,h),2,border_radius=12)

    label = font.render(text,True,(0,0,0))

    screen.blit(label,(x + w/2 - label.get_width()/2,
                       y + h/2 - label.get_height()/2))


def draw_chips(screen,font,x,y,amount):

    colors = [(200,0,0),(0,0,200),(0,150,0),(220,180,0)]

    stack = min(amount//100,6)

    for i in range(stack):
        pygame.draw.circle(screen,colors[i%4],(x,y-i*4),10)

    txt = font.render(str(amount),True,(255,255,255))
    screen.blit(txt,(x-15,y+10))