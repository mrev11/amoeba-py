print(__name__)

import sys
import time
import traceback 
#traceback.print_stack()

import mod_sizes        as size

from mod_gtk_proxy      import *
from mod_cell           import figure
from mod_cell           import topcell
from mod_cell           import getmovecount
from mod_cell           import cellidx
from mod_draw_ctx       import *
from mod_draw_table     import *
from mod_draw_cell      import *


#-----------------------------------------------------------------------------------------
class draw():
    pass

draw.topidx=None        # utoljara foltett top ko indexe
draw.altidx=None        # utoljara foltett alt ko indexe

draw.figx=2
draw.figo=1

draw.FIG_EMPTY =  0
draw.FIG_X     =  1
draw.FIG_O     =  2
draw.FIG_XA    =  3
draw.FIG_OA    =  4
draw.FIG_XT    =  5
draw.FIG_OT    =  6

draw.circle_normal=-1

#-----------------------------------------------------------------------------------------
def circle_normal(move):
    draw.circle_normal=move


#-----------------------------------------------------------------------------------------
def stabilize():
    drawing_area().queue_draw()
    time.sleep(0.01)
    while(gtk.events_pending()):
        gtk.main_iteration()

# hulye hack:
# sleep nelkul nem determinisztikus modon
# neha hatastalan (elmarad az ujrarajzolas)

#-----------------------------------------------------------------------------------------
def drawcell(cx=None,fig=None):

    if( cx==None ):
        return None

    if( fig==None ):
        fig=figure(cx)
        if( fig==draw.figx ):
            fig=draw.FIG_X
        elif( fig==draw.figo ):
            fig=draw.FIG_O
        else:
            fig=draw.FIG_EMPTY

        if( cx==draw.topidx ):
            draw.topidx=None

        if( cx==draw.altidx ):
            draw.altidx=None

    elif( fig==draw.FIG_OA  or  fig==draw.FIG_XA ):
        draw.altidx=cx

    elif( fig==draw.FIG_OT  or  fig==draw.FIG_XT ):
        draw.topidx=cx


#-----------------------------------------------------------------------------------------
def drawalt():

    top=topcell()
    if( top==None ):
        return None

    fig=figure(top)

    if( fig==draw.figx ):
        fig=draw.FIG_XA

    elif( fig==draw.figo ):
        fig=draw.FIG_OA

    else:
        fig=draw.FIG_EMPTY

    drawcell(top,fig)


#-----------------------------------------------------------------------------------------
def drawtop():

    top=topcell()
    if( top==None ):
        return None

    fig=figure(top)

    if( fig==draw.figx ):
        fig=draw.FIG_XT

    elif( fig==draw.figo ):
        fig=draw.FIG_OT

    else:
        fig=draw.FIG_EMPTY

    drawcell(top,fig)


#-----------------------------------------------------------------------------------------
def drawall():
    grid()

    for mc in range(getmovecount()):
        cx=cellidx(mc)

        if( 0<=draw.circle_normal<=mc ):
            cairo_circle_small()

        fig=figure(cx)
        if( fig==draw.figx ):
            if( cx==draw.topidx ):
                fig=draw.FIG_XT
            elif( cx==draw.altidx ):
                fig=draw.FIG_XA
            else:
                fig=draw.FIG_X

        elif( fig==draw.figo ):
            if( cx==draw.topidx ):
                fig=draw.FIG_OT
            elif( cx==draw.altidx ):
                fig=draw.FIG_OA
            else:
                fig=draw.FIG_O
        else:
            fig=draw.FIG_EMPTY

        x=cx%size.TABLESIZE
        y=cx//size.TABLESIZE
        cairo_drawcell(x,y,fig)

    cairo_circle_normal()

# Tenyleges rajzolas kizarolag akkor van,
# amikor a gtk meghivja a cb_draw() callback fuggvenyt.
# A cb_draw meghivasat az valtja ki, hogy a program
# meghivja a stabilize() fuggvenyt. Az olyan fuggvenyek, 
# mint drawcell, drawtop ... csak nyilvantartast vezetnek, 
# ami alapjan a drawall() krajzolja az egesz tablat.
# Kovetkezmeny: drawall meghivasaank egyedul cb_draw-bol
# van ertelme, minden egyeb helyrol hatastalan.

#-----------------------------------------------------------------------------------------
