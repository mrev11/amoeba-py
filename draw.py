
from gtk_proxy  import gtk
from gtk_proxy  import gdk

from sizes      import *

from draw_cairo import grid


#-----------------------------------------------------------------------------------------
def drawall(deltop=False):
    grid()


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
def alt(x,y,z):
    if x:
        return y
    else:
        return z

#-----------------------------------------------------------------------------------------
