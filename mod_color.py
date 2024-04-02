print(__name__)

import cairo
import mod_options as opt

#-----------------------------------------------------------------------------------------
def draw_black(context):
    context.set_source_rgb(0,0,0)

#-----------------------------------------------------------------------------------------
def draw_white(context):
    context.set_source_rgb(1,1,1)

#-----------------------------------------------------------------------------------------
def draw_empty(context):
    tabcolor=opt.data.tablecolor
    context.set_source_rgb(tabcolor[0],tabcolor[1],tabcolor[2])

#-----------------------------------------------------------------------------------------
def draw_backgr(context):
    bc=0xb8/256.0
    context.set_source_rgb(bc,bc,bc)


#-----------------------------------------------------------------------------------------
def setcolor(ctx,fig):
    if( fig==0 ):
        draw_empty(ctx);
    elif( fig&1 ):
        draw_black(ctx);
    else:
        draw_white(ctx);

#-----------------------------------------------------------------------------------------
