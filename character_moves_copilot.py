from pico2d import *
import math

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')

x, y = 400, 90

def draw_scene(x, y):
    clear_canvas()
    grass.draw(400, 30)
    character.draw(x, y)
    update_canvas()
    delay(0.01)

def move_rectangle():
    global x, y
    # x가 785까지 증가
    while x < 785:
        x += 2
        draw_scene(x, y)
    # y가 560까지 증가
    while y < 560:
        y += 2
        draw_scene(x, y)
    # x가 15까지 감소
    while x > 15:
        x -= 2
        draw_scene(x, y)
    # y가 90까지 감소
    while y > 90:
        y -= 2
        draw_scene(x, y)
    # 마지막으로 400, 90으로 이동
    while x < 400:
        x += 2
        draw_scene(x, y)
    while x > 400:
        x -= 2
        draw_scene(x, y)

def move_triangle():
    global x, y
    # 15,560으로 직선 이동 (x, y가 동시에 목표에 도달)
    target_x, target_y = 15, 560
    steps = max(abs(x - target_x), abs(y - target_y)) // 2
    dx = (target_x - x) / steps
    dy = (target_y - y) / steps
    for _ in range(int(steps)):
        x += dx
        y += dy
        draw_scene(int(x), int(y))
    x, y = target_x, target_y
    draw_scene(x, y)
    # 15,90으로 y만 감소
    while y > 90:
        y -= 2
        draw_scene(x, y)
    # 400,90으로 x만 증가
    while x < 400:
        x += 2
        draw_scene(x, y)

def move_circle():
    global x, y
    center_x, center_y = 400, 300
    radius = 210  # 300 - 90 = 210
    steps = 360
    # 400,90에서 시작해서 시계방향으로 한 바퀴 돌기
    for angle in range(0, 361):
        rad = math.radians(-angle)  # 음수 각도로 시계방향 회전
        x = int(center_x + radius * math.sin(rad))
        y = int(center_y - radius * math.cos(rad))
        draw_scene(x, y)
    x, y = 400, 90  # 원점 복귀
    draw_scene(x, y)

while True:
    #move_rectangle()
    #move_triangle()
    move_circle()

close_canvas()
