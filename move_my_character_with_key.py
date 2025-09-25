from pico2d import *

open_canvas()

backPlace = load_image('TUK_GROUND.png')
characterStand = load_image('character.png')
characterRun = load_image('animation_sheet.png')

running = True      #계속 while문을 돌릴지 결정하는 변수
moving = False    #캐릭터가 움직이는지 확인하는 변수

def handle_events():
    global running, moving, dirX, dirY

    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running=False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_RIGHT:
                dirX+=1
                moving=True
            elif event.key == SDLK_LEFT:
                dirX-=1
                moving=True
            elif event.key == SDLK_UP:
                dirY+=1
                moving=True
            elif event.key == SDLK_DOWN:
                dirY-=1
                moving=True
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT:
                dirX-=1
                moving=False
            elif event.key == SDLK_LEFT:
                dirX+=1
                moving=False
            elif event.key == SDLK_UP:
                dirY-=1
                moving=False
            elif event.key == SDLK_DOWN:
                dirY+=1
                moving=False

x=400
y=300
frame=0
dirX=dirY=0
while running:
    clear_canvas()
    backPlace.draw(400,300)
    if moving:
        characterRun.clip_draw(frame*100,100,100,100,x,y)
    else:
        characterStand.draw(x,y)
    update_canvas()

    handle_events()
    if not running:
        break

    frame=(frame+1)%8
    if x+dirX*5<40 or x+dirX*5>760:
        x=x
    elif y+dirY*5<40 or y+dirY*5>560:
        y=y
    else:
        x+=dirX*5
        y+=dirY*5
    delay(0.05)

close_canvas()
