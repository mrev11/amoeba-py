print(__name__)


import math
import cairo

from mod_gtk_proxy import *


#-----------------------------------------------------------------------------------------
def circle_image(size,fg,bg):

    # circle_image(size,(fg_r,fg_g,fg_b),(bg_r,bg_g,bg_b)) -> image

    surface=cairo.ImageSurface(cairo.FORMAT_RGB24,size,size)
    context=cairo.Context(surface)

    # background    
    context.set_source_rgb(bg[0],bg[1],bg[2])
    context.rectangle(0,0,size,size)
    context.fill()

    # foreground
    context.set_source_rgb(fg[0],fg[1],fg[2])
    context.arc(size/2,size/2,size/3,0,2*math.pi);
    context.fill()
        
    return gtk.Image.new_from_surface(surface)

#-----------------------------------------------------------------------------------------
    