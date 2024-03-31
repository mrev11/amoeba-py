print(__name__)

from gtk_proxy  import gtk
from gtk_proxy  import gdk

from sizes      import *
from cell       import figure

#-----------------------------------------------------------------------------------------
def validpos(event):

    x,y=event.get_coords()
    flg,but=gdk.EventButton.get_button(event)
    #flg mindig True, but=1,2,3 -- bal,közép,jobb

    x-=ORIGO_X; ix=int(x/CELLSIZE)
    y-=ORIGO_Y; iy=int(y/CELLSIZE)

    if( ix<0 or TABLESIZE<=ix ):
        return None

    elif( iy<0 or TABLESIZE<=iy ):
        return None

    elif( figure(iy*TABLESIZE+ix)!=0 ):
        return None

    elif(abs(x-(ix+0.5)*CELLSIZE)>CELLSIZE/3):
        return None

    elif(abs(y-(iy+0.5)*CELLSIZE)>CELLSIZE/3):
        return None

    return (but,ix,iy)

#-----------------------------------------------------------------------------------------
