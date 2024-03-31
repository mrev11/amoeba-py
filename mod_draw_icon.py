print(__name__)

import math
import cairo

from mod_gtk_proxy import *


def amoeba_icon():
    surface=cairo.ImageSurface(cairo.FORMAT_RGB24, 100, 100)
    cr=cairo.Context(surface)

    #background
    r=0.77
    g=0.66
    b=0.22
    cr.set_source_rgb(r,g,b)    
    cr.rectangle(0,0,100,100)
    cr.fill()

    #grid
    cr.set_source_rgb(0,0,0)    
    cr.set_line_width(3)
    cr.move_to(50,0)
    cr.line_to(50,100)
    cr.move_to(0,50)
    cr.line_to(100,50)
    cr.stroke()

    #black circles
    cr.set_source_rgb(0,0,0)    
    cr.new_sub_path()
    cr.arc(25,25,14,0,2*math.pi)
    cr.fill()
    cr.new_sub_path()
    cr.arc(75,75,14,0,2*math.pi)
    cr.fill()

    #white circles
    cr.set_source_rgb(1,1,1)    
    cr.new_sub_path()
    cr.arc(25,75,14,0,2*math.pi)
    cr.fill()
    cr.new_sub_path()
    cr.arc(75,25,14,0,2*math.pi)
    cr.fill()

    # ez mukodik
    # surface.write_to_png("/tmp/amoeba.png")
    # image=Gtk.Image.new_from_file("/tmp/amoeba.png")
    # pixbuf=image.get_pixbuf() 

    # ez nem mukodik (miert nem?)
    # image=Gtk.Image.new_from_surface(surface)
    # pixbuf=image.get_pixbuf() 
    # pixbuf=Gtk.Image.get_pixbuf(image)

    pixbuf=gdk.pixbuf_get_from_surface(surface,0,0,100,100)

    return pixbuf


