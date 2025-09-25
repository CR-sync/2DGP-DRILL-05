from pico2d import *

open_canvas()

backPlace = load_image('TUK_GROUND.png')
characterStand = load_image('character.png')
characterRun = load_image('animation_sheet.png')

def handle_events():

    events = get_events()
    for event in events:
        pass


close_canvas()