import pgzrun
WIDTH = 400
HEIGHT = 400
s = Actor("galaga")
s.y = 362.325
s.x = 200
i = 0
def draw():
    global i
    i += 1
    if i == 5:
        i = 1
        screen.fill("black")
    s.draw()




def update():
    if keyboard.a or keyboard.left and s.x > 36:
        s.x -= 10
    if not s.x > 36:
        s.x = 36
    if keyboard.d or keyboard.right and s.x < 364:
        s.x += 10
    






pgzrun.go()