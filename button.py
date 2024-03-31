print(__name__)

from gtk_proxy  import gtk
from gtk_proxy  import gdk


#-----------------------------------------------------------------------------------------
def button_with_mnemonic_from_stock(labtxt,stock_id,cb=None):
    box=gtk.HBox()
    box.set_border_width(2)
    image=gtk.Image.new_from_stock(stock_id,3)
    label=gtk.Label(labtxt)
    label.set_use_underline(True)
    box.pack_start(image,0,0,3)
    box.pack_start(label,0,0,3)
    button=gtk.Button()
    button.add(box)
    if( not cb==None ):
        button.connect("clicked",cb)

    return button

#-----------------------------------------------------------------------------------------




