from pico2d import *

open_canvas()

x = 400
y = 90

boy = load_image('character.png')
grass = load_image('grass.png')

def move_right_half():
    global x, y
    while x < 785:
        x += 2
        drawall(x, y)


def drawall(x, y):
    clear_canvas()
    grass.draw_now(400, 30)
    boy.draw_now(x, y)
    delay(0.01)


def move_up():
    global x, y
    while y < 560:
        y += 2
        drawall(x, y)


def move_left():
    global x, y
    while x > 15:
        x -= 2
        drawall(x, y)


def move_down():
    global x, y
    while y > 90:
        y -= 2
        drawall(x, y)


def move_left_half():
    global x, y
    while x < 400:
        x += 2
        drawall(x, y)


def rectangle_draw():
    move_right_half()
    move_up()
    move_left()
    move_down()
    move_left_half()


def moveto_left_up(tan):
    global x, y
    while 15 < x:
        x -= 2
        y -= 2 * tan
        drawall(x, y)


def triangle_draw():
    tan = (560 - y) / (15 - x)
    moveto_left_up(tan)
    move_down()
    move_left_half()


def circle_draw():
    radius = 600 / 2 - 90
    for i in range(0, 360, 2):
        angle = (270 - i) * 3.14 / 180
        x = 400 + radius * math.cos(angle)
        y = 300 + radius * math.sin(angle)
        drawall(x, y)


while True:
    #rectangle_draw()
    triangle_draw()
    circle_draw()


close_canvas()