from pico2d import *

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

while True:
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
    delay(1)

close_canvas()
