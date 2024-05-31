print(__name__)

from mod_gtk_proxy  import *


DEBUG=True
DEBUG=False

if DEBUG:
#-----------------------------------------------------------------------------------------
  def hbox(parent,expand=True,fill=True,padding=0):
    frm=gtk.Frame()
    box=gtk.HBox()
    frm.add(box)
    parent.pack_start(frm,expand,fill,padding)
    return box

  def vbox(parent,expand=True,fill=True,padding=0):
    frm=gtk.Frame()
    box=gtk.VBox()
    frm.add(box)
    parent.pack_start(frm,expand,fill,padding)
    return box


else:
#-----------------------------------------------------------------------------------------
  def hbox(parent,expand=True,fill=True,padding=0):
    box=gtk.HBox()
    parent.pack_start(box,expand,fill,padding)
    return box

  def vbox(parent,expand=True,fill=True,padding=0):
    box=gtk.VBox()
    parent.pack_start(box,expand,fill,padding)
    return box

# sajat boxok
# ideiglenesen bordert kap
# fejleszteskor latszodjon, hol van


#-----------------------------------------------------------------------------------------
