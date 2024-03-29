
from gtk_proxy  import gtk
from gtk_proxy  import gdk

from sizes      import *
from stabilize  import *

from cell       import figure
from cell       import topcell
from cell       import movecount

import draw_ctx
import draw_table
import draw_cell


class draw():
    pass

draw.topidx=None # last index
draw.topfig=None

draw.figx=2
draw.figo=1
draw.queue=False

draw.FIG_EMPTY =  0
draw.FIG_X     =  1
draw.FIG_O     =  2
draw.FIG_XA    =  3
draw.FIG_OA    =  4
draw.FIG_XT    =  5
draw.FIG_OT    =  6


#-----------------------------------------------------------------------------------------
def drawall(deltop=False):

    draw_table.grid()

    """
    drawcell(0,0)
    drawcell(1,1)
    drawcell(2,2)
    drawcell(3,3)
    drawcell(4,4)
    drawcell(5,5)
    drawcell(6,6)
    """

    if( deltop ):
        draw.topidx=None
        draw.topfig=None

    tx=draw.topidx
    tf=draw.topfig

    for cx in range(0,MAXCELLS):
        if( cx==tx ):
            drawcell(cx,tf)
        else:
            drawcell(cx)

    # törlőd(het)nek    
    draw.topidx=tx
    draw.topfig=tf
 

        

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
    stabilize()



#-----------------------------------------------------------------------------------------
def drawtop():

    top=topcell()

    if( top==None ):
        draw_ctx.drawing_area().queue_draw()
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
    draw_ctx.drawing_area().queue_draw()

    return None


#-----------------------------------------------------------------------------------------
def drawclean(flag=None):
    if( not flag==None  ):
        drawclean.flag=flag
    elif( drawclean.flag ):
        drawall()
        drawclean.flag=False

drawclean.flag=False # static


#-----------------------------------------------------------------------------------------
def alt(x,y,z):
    if x:
        return y
    else:
        return z


#-----------------------------------------------------------------------------------------
def numlayout(n):
    label=[None]*100
    x=n+1
    if label[x]==None:
        if CELLSIZE>=40:
            label[x]=gtk.Label( "<b>"+str(n)+"</b>" )
            label[x].set_use_markup
        else:
            label[x]=gtk.Label(str(n))
    return label[x].get_layout



#-----------------------------------------------------------------------------------------
