print(__name__)

import sys
import traceback 
#traceback.print_stack()

import mod_sizes        as size

from mod_gtk_proxy      import *
from mod_cell           import figure
from mod_cell           import topcell
from mod_draw_ctx       import *
from mod_draw_table     import *
from mod_draw_cell      import *


#-----------------------------------------------------------------------------------------
class draw():
    pass

draw.topidx=None        # utoljara foltett ko indexe
draw.topfig=None        # utoljara foltett ko tipusa


draw.figx=2
draw.figo=1

draw.FIG_EMPTY =  0
draw.FIG_X     =  1
draw.FIG_O     =  2
draw.FIG_XA    =  3
draw.FIG_OA    =  4
draw.FIG_XT    =  5
draw.FIG_OT    =  6


#-----------------------------------------------------------------------------------------
def invalidate():
    drawing_area().queue_draw()


#-----------------------------------------------------------------------------------------
def stabilize():
    while(gtk.events_pending()):
        gtk.main_iteration()
        #print("draw.stabilize")


#-----------------------------------------------------------------------------------------
def drawcell(cx,fig=None):

    x=cx%size.TABLESIZE
    y=cx//size.TABLESIZE

    if( fig==None ):
        fig=figure(cx)
        if( fig==draw.figx ):
            fig=draw.FIG_X
        elif( fig==draw.figo ):
            fig=draw.FIG_O
        else:
            fig=draw.FIG_EMPTY

        draw.topidx=None
        draw.topfig=None

    cairo_drawcell(x,y,fig)



#-----------------------------------------------------------------------------------------
def drawalt():

    top=topcell()
    if( top==None ):
        return None

    fig=figure(top)

    if( fig==draw.figx ):
        fig=draw.FIG_XA
        draw.topidx=top
        draw.topfig=fig

    elif( fig==draw.figo ):
        fig=draw.FIG_OA
        draw.topidx=top
        draw.topfig=fig

    else:
        fig=draw.FIG_EMPTY
        draw.topidx=top
        draw.topfig=fig

    drawcell(top,fig)


#-----------------------------------------------------------------------------------------
def drawtop():

    top=topcell()
    if( top==None ):
        return None

    fig=figure(top)

    if( fig==draw.figx ):
        fig=draw.FIG_XT
        draw.topidx=top
        draw.topfig=fig

    elif( fig==draw.figo ):
        fig=draw.FIG_OT
        draw.topidx=top
        draw.topfig=fig

    else:
        fig=draw.FIG_EMPTY
        draw.topidx=None
        draw.topfig=None
    drawcell(top,fig)


#-----------------------------------------------------------------------------------------
def drawall(deltop=False):

    if( deltop ):
        # new/load 
        draw.topidx=None
        draw.topfig=None

    grid()

    # save
    tx=draw.topidx
    tf=draw.topfig

    for cx in range(0,size.MAXCELLS):
        if( cx==tx ):
            drawcell(cx,tf)
        else:
            drawcell(cx)

    # restore
    draw.topidx=tx
    draw.topfig=tf

#-----------------------------------------------------------------------------------------
def alt(x,y,z):
    if x:
        return y
    else:
        return z


#-----------------------------------------------------------------------------------------
