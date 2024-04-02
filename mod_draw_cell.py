print(__name__)


import math
import cairo

import mod_sizes    as size

from mod_gtk_proxy  import *
from mod_draw_ctx   import *
from mod_color      import *


#-----------------------------------------------------------------------------------------
def cairo_drawcell(x,y,fig):

    context=cairo_context()

    cs=size.CELLSIZE
    rd=size.RADIUS

    # fig==0 empty
    # fig==1 black
    # fig==2 white
    # fig==3 alt-black
    # fig==4 alt-white
    # fig==5 top-black
    # fig==6 top-white

    if( fig==0 ):
        rd+=1

    context.new_sub_path()
    context.arc(size.ORIGO_X+x*cs+cs/2, size.ORIGO_Y+y*cs+cs/2,rd,0,2*math.pi)
    setcolor(context,fig)
    context.fill()

    if( fig>=3 ):
        rd=size.RADIUS*0.75
        context.new_sub_path()
        context.arc(size.ORIGO_X+x*cs+cs/2, size.ORIGO_Y+y*cs+cs/2,rd,0,2*math.pi)
        setcolor(context,0)
        context.fill()

    if( fig>=5 ):
        rd=size.RADIUS*0.4
        context.new_sub_path()
        context.arc(size.ORIGO_X+x*cs+cs/2, size.ORIGO_Y+y*cs+cs/2,rd,0,2*math.pi)
        setcolor(context,fig)
        context.fill()

    #drawcell.count=getattr(drawcell,"count",0)
    #print("drawcell(%d): x=%d y=%d fig=%d" % (drawcell.count,x,y,fig))
    #drawcell.count+=1


#----------------------------------------------------------------------------------------
