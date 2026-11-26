import pygame
import sys
import random

from font import get_font
from minigame2.scripts2.art import Locker, pin, filer, coin, screwdriver, qte_bar, qte_button

pygame.init()

has_no_options = False
art = {}
# [breakpoint val for pin since there are 3 pin sprites]
PinBreakVal = 0

def game2(screen):
    global has_no_options
    global art
    global PinBreakVal

    WIDTH, HEIGHT = screen.get_size()
    clock = pygame.time.Clock()
    dt = 0

    art.update(filer())
    art.update(pin())
    art.update(Locker())
    art.update(coin())
    art.update(screwdriver())
    art.update(qte_bar())
    art.update(qte_button())

    rect_obj_1 = pygame.Rect(1165, 100, 100, 100)
    rect_obj_2 = pygame.Rect(1165, 250, 100, 100)
    rect_obj_3 = pygame.Rect(1165, 400, 100, 100)
    rect_obj_4 = pygame.Rect(1165, 550, 100, 100)

    rect_obj_broken_1 = pygame.Rect(0, 100, 100, 100)
    rect_obj_broken_2 = pygame.Rect(0, 250, 100, 100)
    rect_obj_broken_3 = pygame.Rect(0, 400, 100, 100)
    rect_obj_broken_4 = pygame.Rect(0, 550, 100, 100)

    qte_bar_red = pygame.Rect(400, 100, 100, 600)
    qte_bar_green_y = float(random.randint(100, 599))
    qte_bar_green = pygame.Rect(400, int(qte_bar_green_y), 100, 100)
    green_bar_speed = 700
    green_bar_direction = 1

    x = 500
    click_point = pygame.Rect(x, random.randint(150, 550), 50, 50)

    # boolean checkers
    has_clicked = False
    has_picked_up = False

    picked_itm_1 = False
    picked_itm_2 = False
    picked_itm_3 = False
    picked_itm_4 = False

    broken_itm_1 = False
    broken_itm_2 = False
    broken_itm_3 = False
    broken_itm_4 = False

    while True:
        screen.fill((30, 30, 30))
        dt = clock.tick(60) / 1000
        has_no_options = False

        screen.blit(art["locker"], (0, 0))
        # pygame.draw.rect(screen, "red", qte_bar_red)
        screen.blit(art["qte_bar"], (400, 100))
        click_it_text = get_font(45).render("CLICK THE GREEN!", True, (255, 255, 255))

        if has_picked_up:
            # pygame.draw.rect(screen, "green", qte_bar_green)
            screen.blit(art["qte_button"], (400, qte_bar_green_y))
            pygame.draw.rect(screen, "white", click_point)  
            screen.blit(click_it_text, (300, 0))

            # qte_bar_green.y += green_bar_speed * green_bar_direction * dt
            qte_bar_green_y += green_bar_speed * green_bar_direction * dt
            qte_bar_green.y = int(qte_bar_green_y)

            if qte_bar_green.top <= qte_bar_red.top:
                green_bar_direction = 1
                qte_bar_green.top = qte_bar_red.top
                qte_bar_green_y = float(qte_bar_green.y)

            if qte_bar_green.bottom >= qte_bar_red.bottom:
                green_bar_direction = -1
                qte_bar_green.bottom = qte_bar_red.bottom
                qte_bar_green_y = float(qte_bar_green.y)
            # if qte_bar_green.top <= qte_bar_red.top:
            #     green_bar_direction = 1
            
            # if qte_bar_green.bottom >= qte_bar_red.bottom:
            #     green_bar_direction = -1

        if picked_itm_1 and has_clicked:
            broken_itm_1 = True
        if picked_itm_2 and has_clicked and PinBreakVal == 0:
            PinBreakVal = 1
            picked_itm_2 = False
        if picked_itm_2 and has_clicked and PinBreakVal == 1:
            PinBreakVal = 2
            broken_itm_2 = True
        if picked_itm_3 and has_clicked:
            broken_itm_3 = True
        if picked_itm_4 and has_clicked:
            broken_itm_4 = True

        if broken_itm_1:
            has_clicked = False
        if broken_itm_2:
            has_clicked = False
        if broken_itm_3:
            has_clicked = False
        if broken_itm_4:
            has_clicked = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.VIDEORESIZE:
                WIDTH, HEIGHT = event.w, event.h
                screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if rect_obj_1.collidepoint(event.pos):
                        picked_itm_1 = True
                        has_picked_up = True
                    if rect_obj_2.collidepoint(event.pos) and PinBreakVal == 0:
                        picked_itm_2 = True                    
                        has_picked_up = True
                    if rect_obj_2.collidepoint(event.pos) and PinBreakVal == 1:
                        picked_itm_2 = True
                        has_picked_up = True
                    if rect_obj_3.collidepoint(event.pos):
                        picked_itm_3 = True
                        has_picked_up = True
                    if rect_obj_4.collidepoint(event.pos):
                        picked_itm_4 = True
                        has_picked_up = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE: 
                    if qte_bar_green.top <= click_point.centery <= qte_bar_green.bottom:
                        print("clicked")
                        has_picked_up = False
                        has_clicked = True

        if picked_itm_1 and has_clicked:
            broken_itm_1 = True
            picked_itm_1 = False
            has_clicked = False
        if picked_itm_2 and has_clicked and PinBreakVal == 0:
            PinBreakVal = 1
            picked_itm_2 = False
            has_clicked = False
        elif picked_itm_2 and has_clicked and PinBreakVal == 1:
            PinBreakVal = 2
            broken_itm_2 = True
            picked_itm_2 = False
            has_clicked = False
        if picked_itm_3 and has_clicked:
            broken_itm_3 = True
            picked_itm_3 = False
            has_clicked = False
        if picked_itm_4 and has_clicked:
            broken_itm_4 = True
            picked_itm_4 = False
            has_clicked = False

        if not broken_itm_1:
            screen.blit(art["coin"], rect_obj_1)
        else:
            screen.blit(art["coin"], rect_obj_broken_1)
        if not broken_itm_2 and PinBreakVal == 0:
            screen.blit(art["pin_normal"], rect_obj_2)
        elif not broken_itm_2 and PinBreakVal == 1:
            screen.blit(art["pin_breaking"], rect_obj_2)
        else:
            screen.blit(art["pin_broken"], rect_obj_broken_2)
        if not broken_itm_3:
            screen.blit(art["filer_normal"], rect_obj_3)
        else:
            screen.blit(art["filer_broken"], rect_obj_broken_3)
        if not broken_itm_4:
            screen.blit(art["screwdriver_normal"], rect_obj_4)
        else:
            screen.blit(art["screwdriver_broken"], rect_obj_broken_4)

        if broken_itm_1 and broken_itm_2 and broken_itm_3 and broken_itm_4:
            has_no_options = True
            break

        pygame.display.update() 
    return has_no_options       