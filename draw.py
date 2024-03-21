
from gtk_proxy  import gtk
from gtk_proxy  import gdk

from sizes      import *
from draw_table import grid
from cell       import figure
from cell       import topcell


FIG_EMPTY =  0
FIG_X     =  1
FIG_O     =  2
FIG_XA    =  3
FIG_OA    =  4
FIG_XT    =  5
FIG_OT    =  6


topidx=None    # last index
topfig=None
ascx=ord('X')
asco=ord('O')


#-----------------------------------------------------------------------------------------
def drawall(deltop=False):
    grid()


#-----------------------------------------------------------------------------------------
def drawcell(cx,fig=None):

    x=cx%TABLESIZE
    y=cx//TABLESIZE
    
    if( fig==None ):
        fig=figure(cx)

        if( fig==ascx ):
            fig=FIG_X
        elif( fig==asco ):
            fig=FIG_O
        else:
            fig=FIG_EMPTY
        
        topidx=None
        topfig=None

    print("DRAWCELL",x,y,fig)

#-----------------------------------------------------------------------------------------
def drawtop():

    top=topcell()

    if( top==None ):
        return None

    fig=figure(top)
    print("drawtop",top,fig, ascx, asco)

    if( fig==ascx ):
        fig=FIG_XT
        topidx=top
        topfig=fig

    elif( fig==asco ):
        fig=FIG_OT
        topidx=top
        topfig=fig

    else:
        fig=FIG_EMPTY
        topidx=None
        topfig=None

    drawcell(top,fig)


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
