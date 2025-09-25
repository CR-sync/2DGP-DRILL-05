from pico2d import *

open_canvas()

backPlace = load_image('TUK_GROUND.png')
characterStand = load_image('character.png')
characterRun = load_image('animation_sheet.png')

running = False

def handle_events():
    global running

    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running=False
        elif event.type == SDL_KEYDOWN:
            pass

frame=0
while True:
    clear_canvas()
    backPlace.draw(400,300)
    if running:
        characterRun.clip_draw(frame*100,100,100,100,400,300)
    else:
        characterStand.draw(400,300)
    update_canvas()

    handle_events()
    if not running:
        break

    frame=(frame+1)%8
    delay(0.05)

close_canvas()