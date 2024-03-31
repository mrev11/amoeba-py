print(__name__)

import cairo

from sizes import *

from draw_ctx   import drawing_area
from draw_ctx   import cairo_context

from color      import draw_black
from color      import draw_white
from color      import draw_empty
from color      import draw_backgr



#-----------------------------------------------------------------------------------------
def grid():
    context=cairo_context()
    #print(context)

    draw_backgr(context)
    context.rectangle(0,0,100+TABLESIZE*CELLSIZE,100+TABLESIZE*CELLSIZE)
    context.fill()

    draw_empty(context)
    context.rectangle(ORIGO_X,ORIGO_Y,TABLESIZE*CELLSIZE,TABLESIZE*CELLSIZE)
    context.fill()

    draw_black(context)
    context.set_line_width(1)

    # horizontal
    for i in range(0,TABLESIZE+1):
        context.move_to(ORIGO_X,                   ORIGO_Y+i*CELLSIZE)
        context.line_to(ORIGO_X+TABLESIZE*CELLSIZE,ORIGO_Y+i*CELLSIZE)

    # vertical
    for i in range(0,TABLESIZE+1):
        context.move_to(ORIGO_X+i*CELLSIZE,ORIGO_Y                   )
        context.line_to(ORIGO_X+i*CELLSIZE,ORIGO_Y+TABLESIZE*CELLSIZE)


    # scale 

    cs=CELLSIZE
    if( cs<=32 ):
        fs=12
    elif( cs<=40 ):
        fs=14
    elif( cs<=48 ):
        fs=16
    elif( cs<=56 ):
        fs=18
    else:
        fs=20
    context.set_font_size(fs)
    #context.select_font_face("Arial",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_NORMAL)
    
    for i in range(0,TABLESIZE):
        dx=ORIGO_X-cs*0.6-cs*alt(i<10,0,0.1)
        dy=ORIGO_Y-cs*0.2
        x=dx+(i+1)*cs
        y=dy
        context.move_to(x,y)
        context.show_text(str(1+i))

    for i in range(0,TABLESIZE):
        dx=ORIGO_X-cs*0.5+alt(i==12,0,4)
        dy=ORIGO_Y-cs*0.4
        x=dx
        y=dy+(i+1)*cs
        context.move_to(x,y)
        context.show_text(chr(97+i))


    context.stroke()


#-----------------------------------------------------------------------------------------
def alt(x,y,z):
    if x:
        return y
    else:
        return z

#-----------------------------------------------------------------------------------------







