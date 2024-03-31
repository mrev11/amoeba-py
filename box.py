print(__name__)

from gtk_proxy  import gtk
from gtk_proxy  import gdk

#-----------------------------------------------------------------------------------------
def hbox(parent,expand=True,fill=True,padding=0):
    frm=gtk.Frame()
    box=gtk.HBox()
    box.set_size_request(100,100)
    frm.add(box)
    parent.pack_start(frm,expand,fill,padding)
    return box

def vbox(parent,expand=True,fill=True,padding=0):
    frm=gtk.Frame()
    box=gtk.VBox()
    box.set_size_request(100,100)
    frm.add(box)
    parent.pack_start(frm,expand,fill,padding)
    return box

def xhbox(parent,expand=True,fill=True,padding=0):
    box=gtk.HBox()
    box.set_size_request(100,100)
    parent.pack_start(box,expand,fill,padding)
    return box

def xvbox(parent,expand=True,fill=True,padding=0):
    box=gtk.VBox()
    box.set_size_request(100,100)
    parent.pack_start(box,expand,fill,padding)
    return box

# sajat boxok
# ideiglenesen meretet kap
# ideiglenesen bordert kap
# fejleszteskor latszodjon, hol van


#-----------------------------------------------------------------------------------------
