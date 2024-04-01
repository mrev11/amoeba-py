print(__name__)

import mod_sizes as size

from mod_gtk_proxy  import *
from mod_cell       import figure

#-----------------------------------------------------------------------------------------
def validpos(event):

    x,y=event.get_coords()
    flg,but=gdk.EventButton.get_button(event)
    #flg mindig True, but=1,2,3 -- bal,közép,jobb

    x-=size.ORIGO_X; ix=int(x/size.CELLSIZE)
    y-=size.ORIGO_Y; iy=int(y/size.CELLSIZE)

    if( ix<0 or size.TABLESIZE<=ix ):
        return None

    elif( iy<0 or size.TABLESIZE<=iy ):
        return None

    elif( figure(iy*size.TABLESIZE+ix)!=0 ):
        return None

    elif(abs(x-(ix+0.5)*size.CELLSIZE)>size.CELLSIZE/3):
        return None

    elif(abs(y-(iy+0.5)*size.CELLSIZE)>size.CELLSIZE/3):
        return None

    return (but,ix,iy)

#-----------------------------------------------------------------------------------------
