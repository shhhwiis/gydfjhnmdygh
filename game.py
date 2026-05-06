import pygame
from random import uniform as func
from time import sleep

pygame.init()
WIDTH, HEIGHT = 400, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("My Game")

clock = pygame.time.Clock()

bound = 5
c2s = 30
white = (255, 255, 255)
black = (0, 0, 0)
x, y = WIDTH // 2, HEIGHT // 2

radius = 10

velocity = 8
vx = velocity * func(-1, 1)
vy = velocity * func(-1, 1)

num = 1.5

border_l = bound + radius
border_r = WIDTH - bound - radius
border_u = bound + radius
border_d = HEIGHT - bound - radius

paddle_height = 10
paddle_width = 80
xp = (WIDTH - paddle_width) // 2
yp = HEIGHT - paddle_height
vp = 10

score = 0

def drawScore():
    win.fill(black)
    pygame.font.init()
    path = pygame.font.match_font("arial")
    Font = pygame.font.Font(path, 30)
    text = f'Game over \n "Your score: {score}"'
    a = Font.render(text, 1, (255, 255, 255))
    win.blit(a, (WIDTH // 2 - 75, HEIGHT // 3))
    pygame.display.update()

def drawWindow():
    win.fill(black)
    pygame.draw.rect(win, white, (0, 0, WIDTH, bound))  # up
    pygame.draw.rect(win, white, (0, 0, bound, HEIGHT))  # left
    pygame.draw.rect(win, white, (WIDTH - bound, 0, bound, HEIGHT))  # right
    # pygame.draw.rect(win, white, (0, HEIGHT - bound, WIDTH, bound))  # down
    pygame.draw.rect(win, white, (xp, yp, paddle_width, paddle_height))
    pygame.draw.circle(win, (0, 255, 0), (x, y), radius)
    pygame.display.update()


run = True

while run:
    clock.tick(c2s)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and xp > bound:
        xp -= vp
    if keys[pygame.K_d] and xp < WIDTH - bound - paddle_width:
        xp += vp

    if x + vx < border_l or x + vx > border_r:
        vx = -vx
    if y + vy < border_u:
        vy = -vy

    if y + vy > border_d:
        if xp <= x + vx <= xp + paddle_width:
            vy = -vy
            vx *= num
            vy *= num
            score += 1
        else:
            drawScore()
            sleep(5)
            run = False

    x += vx
    y += vy
    drawWindow()

pygame.quit()
