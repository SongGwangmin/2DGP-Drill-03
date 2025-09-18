from pico2d import *

open_canvas()

x = 400
y = 90

def move_half():
    global x, y
    for i in range(0, 200):
        x += 2
        delay(0.01)


def move_up():
    pass


def move_left():
    pass


def move_down():
    pass


def rectangle_draw():
    move_half()
    move_up()
    move_left()
    move_down()
    move_half()


def triangle_draw():
    print('triangle draw')


def circle_draw():
    print('circle draw')


while True:
    rectangle_draw()
    triangle_draw()
    circle_draw()


close_canvas()