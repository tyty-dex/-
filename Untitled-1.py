from pygame import *
from random import choice

init() # Инициализация для работы шрифтов
back_left, back_right = (0, 100, 255), (255, 50, 50) # Синий и красный
win_w, win_h = 600, 500
window = display.set_mode((win_w, win_h))
clock, fps = time.Clock(), 60
font_score = font.SysFont("Arial", 30, bold=True)

ball_img = transform.scale(image.load('мяч.png'), (40, 40))
ball_rect = ball_img.get_rect()

score_l, score_r = 0, 0

def reset_ball():
    ball_rect.center = (win_w // 2, win_h // 2)
    return choice([-4, 4]), choice([-4, 4])

bx, by = reset_ball()
p1, p2 = Rect(10, 200, 15, 90), Rect(575, 200, 15, 90)

game = True
while game:
    for e in event.get():
        if e.type == QUIT: game = False

    k = key.get_pressed()
    if k[K_w] and p1.y > 0: p1.y -= 5
    if k[K_s] and p1.y < 410: p1.y += 5
    if k[K_UP] and p2.y > 0: p2.y -= 5
    if k[K_DOWN] and p2.y < 410: p2.y += 5

    ball_rect.x += bx
    ball_rect.y += by

    if ball_rect.y < 0 or ball_rect.y > 460: by *= -1
    if ball_rect.colliderect(p1) or ball_rect.colliderect(p2): bx *= -1

    if ball_rect.x < -40:
        score_r += 1
        bx, by = reset_ball()
    if ball_rect.x > 600:
        score_l += 1
        bx, by = reset_ball()

    # Отрисовка фона
    draw.rect(window, back_left, (0, 0, 300, 500))
    draw.rect(window, back_right, (300, 0, 300, 500))
    draw.rect(window, (255, 255, 255), (298, 0, 4, 500)) # Белая полоса

    # Отрисовка счета
    s_txt = font_score.render(f"{score_l} : {score_r}", True, (0, 0, 0))
    window.blit(s_txt, (win_w // 2 - 30, 10))

    window.blit(ball_img, ball_rect)
    draw.rect(window, (255, 255, 255), p1)
    draw.rect(window, (255, 255, 255), p2)
    
    display.update()
    clock.tick(fps)






# from pygame import *
# from random import choice

# init()
# back_left, back_right = (0, 100, 255), (255, 50, 50)
# win_w, win_h = 600, 500
# window = display.set_mode((win_w, win_h))
# clock, fps = time.Clock(), 60
# font_score = font.SysFont("Arial", 30, bold=True)

# ball_img = transform.scale(image.load('мяч.png'), (40, 40))
# ball_rect = ball_img.get_rect()

# score_l, score_r = 0, 0

# def reset_ball():
#     ball_rect.center = (win_w // 2, win_h // 2)
#     # Мяч летит со скоростью 7
#     return choice([-7, 7]), choice([-7, 7])

# bx, by = reset_ball()
# p1, p2 = Rect(10, 200, 15, 90), Rect(575, 200, 15, 90)

# game = True
# while game:
#     for e in event.get():
#         if e.type == QUIT: game = False

#     k = key.get_pressed()
#     # Твоя скорость — 9 (ты быстрее бота)
#     if k[K_w] and p1.y > 0: p1.y -= 9 
#     if k[K_s] and p1.y < 410: p1.y += 9

#     # ЛОГИКА БОТА (Средний уровень)
#     # Бот реагирует на мяч, только если он на его стороне (x > 200)
#     if ball_rect.x > 200:
#         # Скорость бота всего 5.5 — он не всегда будет успевать!
#         if p2.centery < ball_rect.centery and p2.bottom < win_h:
#             p2.y += 5.5
#         if p2.centery > ball_rect.centery and p2.top > 0:
#             p2.y -= 5.5

#     ball_rect.x += bx
#     ball_rect.y += by

#     if ball_rect.y < 0 or ball_rect.y > 460: by *= -1
    
#     # Отскок
#     if ball_rect.colliderect(p1) or ball_rect.colliderect(p2): 
#         bx *= -1.05 # Мяч чуть-чуть ускоряется при ударе

#     if ball_rect.x < -40:
#         score_r += 1
#         bx, by = reset_ball()
#     if ball_rect.x > 600:
#         score_l += 1
#         bx, by = reset_ball()

#     draw.rect(window, back_left, (0, 0, 300, 500))
#     draw.rect(window, back_right, (300, 0, 300, 500))
#     draw.rect(window, (255, 255, 255), (298, 0, 4, 500))

#     s_txt = font_score.render(f"{score_l} : {score_r}", True, (0, 0, 0))
#     window.blit(s_txt, (win_w // 2 - 30, 10))

#     window.blit(ball_img, ball_rect)
#     draw.rect(window, (255, 255, 255), p1)
#     draw.rect(window, (255, 255, 255), p2)
    
#     display.update()
#     clock.tick(fps)

