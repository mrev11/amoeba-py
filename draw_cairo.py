
import cairo

from globals    import *


#-----------------------------------------------------------------------------------------
def drawing_area(area=None):
    if not area==None:
        drawing_area.area=area
    else:
        area=drawing_area.area
    return area    


def cairo_context(context=None):
    if not context==None:
        cairo_context.context=context
    else:
        context=cairo_context.context
    return context


#-----------------------------------------------------------------------------------------
def draw_black(context):
    context.set_source_rgb(0,0,0)

def draw_white(context):
    context.set_source_rgb(1,1,1)

def draw_empty(context):
    tabcolor=[0.77,0.66,0.22]
    context.set_source_rgb(tabcolor[0],tabcolor[1],tabcolor[2])

def draw_backgr(context):
    bc=0xc8/256.0
    context.set_source_rgb(bc,bc,bc)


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
    
    context.set_font_size(alt(cs<=40,16,18))
    context.select_font_face("Arial",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
    
    for i in range(0,TABLESIZE):
        dx=ORIGO_X-cs*0.6-cs*alt(i<10,0,0.1)
        dy=ORIGO_Y-cs*0.3
        x=dx+(i+1)*cs
        y=dy
        context.move_to(x,y)
        context.show_text(str(1+i))

    for i in range(0,TABLESIZE):
        dx=ORIGO_X-cs*0.6+alt(i==12,0,4)
        dy=ORIGO_Y-cs*0.3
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







