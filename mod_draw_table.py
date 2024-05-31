print(__name__)

import cairo

import mod_sizes    as size
from mod_draw_ctx   import *
from mod_color      import *


#-----------------------------------------------------------------------------------------
def grid():
    context=cairo_context()
    #print(context)

    draw_backgr(context)
    context.rectangle(0,0, 200+size.TABLESIZE*size.CELLSIZE,
                           200+size.TABLESIZE*size.CELLSIZE)
    context.fill()

    draw_empty(context)
    context.rectangle( size.ORIGO_X,
                       size.ORIGO_Y, size.TABLESIZE*size.CELLSIZE,
                                     size.TABLESIZE*size.CELLSIZE)
    context.fill()

    draw_black(context)
    context.set_line_width(1)

    # horizontal
    for i in range(0,size.TABLESIZE+1):
        context.move_to(size.ORIGO_X,                             size.ORIGO_Y+i*size.CELLSIZE)
        context.line_to(size.ORIGO_X+size.TABLESIZE*size.CELLSIZE,size.ORIGO_Y+i*size.CELLSIZE)

    # vertical
    for i in range(0,size.TABLESIZE+1):
        context.move_to(size.ORIGO_X+i*size.CELLSIZE,size.ORIGO_Y                   )
        context.line_to(size.ORIGO_X+i*size.CELLSIZE,size.ORIGO_Y+size.TABLESIZE*size.CELLSIZE)


    # scale 

    cs=size.CELLSIZE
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
    
    for i in range(0,size.TABLESIZE):
        dx=size.ORIGO_X-cs*0.6-cs*alt(i<9,0,0.1)
        dy=size.ORIGO_Y-cs*0.2
        x=dx+(i+1)*cs
        y=dy
        context.move_to(x,y)
        context.show_text(str(1+i))

    for i in range(0,size.TABLESIZE):
        dx=size.ORIGO_X-cs*0.5+alt(i==12,0,4)
        dy=size.ORIGO_Y-cs*0.4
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







