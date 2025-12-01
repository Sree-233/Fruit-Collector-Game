import pgzrun
import random 

WIDTH = 600
HEIGHT = 400

basket = Actor('basket_new')
basket.pos = (WIDTH//2, HEIGHT-50)
fruit = Actor('apple2')
fruit.pos = (random.randint(50, WIDTH-50),0)


score = 0
lives = 3
def draw():
    screen.clear()
    screen.blit('snowscene',(0,0)) 
    basket.draw()
    fruit.draw()
    screen.draw.text(f'Score: {score}',(10,10), fontsize=30, color = 'white')
    screen.draw.text(f'Lives: {lives}',(10,50), fontsize=30, color = 'white')
    if lives <= 0:
        screen.fill('pink')
        screen.draw.text('Time is up! Your final score:' +str(score), midtop=(WIDTH/2,10), fontsize = 40, color = 'red')
def update():
    global score, lives
    if keyboard.left and basket.x > 50:
        basket.x -=5
    if keyboard.right and basket.x < WIDTH -50:
        basket.x +=5
    fruit.y+=3

    if fruit.colliderect(basket):
        score+=1
        fruit.pos=(random.randint(50,WIDTH-50),0)
    if fruit.y > HEIGHT:
        lives-=1
        fruit.pos=(random.randint(50,WIDTH-50),0)
pgzrun.go()

