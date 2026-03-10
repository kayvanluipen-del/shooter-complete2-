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
direction = 1
level = 1
gameover = False

bullets = []
enemies = []

def create_bugs():
    global enemies
    enemies = []
    total = 8 + level
    for x in range(total):
        bug=Actor("bug")
        bug.x = 100 + (x % 10)* 90
        bug.y = 8- + (x // 10)* 60
        enemies.append(bug)

create_bugs()

def on_key_down(key):
    if key==keys.SPACE and not gameover:
        bullet = Actor("bullet")
        bullet.x = ship.x 
        bullet.y = ship.y - 50
        bullets.append(bullet)

def update():
    global score, direction, speed, level, gameover
    if gameover:
        return
    moveDown = False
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
    if len(enemies) > 0 and (enemies[-1].x > WIDTH - 80 or enemies[0].x < - 80):
        direction = direction * -1
        moveDown = True

    for bug in enemies[:]:
        bug.x += speed * direction
        if moveDown:
            bug.y += 40
        if bug.y > HEIGHT - 100:
            gameover = True
        for bullet in bullets:
            if bug.colliderect(bullet):
                enemies.remove(bug)
                bullets.remove(bullet)
                score += 1
                break
    if len(enemies)==0:
        level+=1
        speed+=1
        create_bugs()

def display_score():
    screen.draw.text("score: " +str(score),(30,30),fontsize = 30,color = "white")
    screen.draw.text("Level: " +str(level),(30,50),fontsize = 30,color = "white")


ship.pos=(WIDTH//2,HEIGHT-50)
def draw():
    screen.fill(BLUE)
    ship.draw() 
    for bullet in bullets:
        bullet.draw()
    for bug in enemies:
        bug.draw()
    display_score()
    if gameover:
        screen.draw.text("Gameover",center=(WIDTH/2,HEIGHT/2),fontsize = 80,color = "white")


pgzrun.go()