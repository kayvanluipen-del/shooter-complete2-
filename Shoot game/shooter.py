import pgzrun
import random

WIDTH = 1200
HEIGHT = 600

WHITE = (255,255,255)
BLUE = (0,0,255)
TITLE = "Galaga"

ship=Actor("galaga")
bug=Actor("bug")

speed = 5
score = 0

bullets = []
enemies = []
enemies.append(Actor("bug"))
enemies[-1].x = 10
enemies[-1].y = -100

def on_key_down(key):
    if key==keys.SPACE:
        bullets.append(Actor("bullet"))
        bullets[-1].x = ship.x
        bullets[-1].y = ship.y - 50

def update():
    global score
    if keyboard.left:
        ship.x -= speed
        if ship.x<0:
            ship.x = 0
        
    elif keyboard.right:
        ship.x += speed
    if ship.x > WIDTH:
            ship.x = WIDTH
    for bullet in bullets:
        if bullet.y <0:
            bullets.remove(bullet)
        else:
            bullet.y -= 10
    for bug in enemies:
        bug.y += 5
        if bug.y > HEIGHT:
            bug.y = -100
            bug.x = random.randint(50,WIDTH-50)
        for bullet in bullets:
            if bug.colliderect(bullet):
                enemies.remove(bug)
                bullets.remove(bullet)
                score += 1
                break

def display_score():
    screen.draw.text(str(score),(50,30))


ship.pos=(WIDTH//2,HEIGHT-50)
def draw():
    screen.fill(BLUE)
    ship.draw()
    for bullet in bullets:
        bullet.draw()
    for bug in enemies:
        bug.draw()
    display_score()


pgzrun.go()