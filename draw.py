print(__name__)

from gtk_proxy  import gtk
from gtk_proxy  import gdk

import sys
import traceback 
#traceback.print_stack()

from sizes      import *

from cell       import figure
from cell       import topcell

import draw_ctx
import draw_table
import draw_cell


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
    draw_ctx.drawing_area().queue_draw()


#-----------------------------------------------------------------------------------------
def stabilize():
    while(gtk.events_pending()):
        gtk.main_iteration()
        #print("draw.stabilize")


#-----------------------------------------------------------------------------------------
def drawcell(cx,fig=None):

    x=cx%TABLESIZE
    y=cx//TABLESIZE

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

    draw_cell.drawcell(x,y,fig)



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

    draw_table.grid()

    # save
    tx=draw.topidx
    tf=draw.topfig

    for cx in range(0,MAXCELLS):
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
