from pico2d import *

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')

x = 400
y = 90

grass.draw_now(400, 30)
character.draw_now(x, y)

delay(2)

close_canvas()
