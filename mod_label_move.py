print(__name__)

from    mod_gtk_proxy   import  *

from    mod_cell        import  topcell
from    mod_cell        import  getmovecount
from    mod_pos2rc      import  pos2rc
from    link            import  symtab

#-----------------------------------------------------------------------------------------
def label_move():

    hbox_move=symtab.gui.hbox_move

    if( label_move.label==None ):
        label_move.label=gtk.Label()
        hbox_move.pack_start(label_move.label,False,False,0)
    
    top=topcell()
    if( top!=None ):
        text="<b>"+str(getmovecount())+":"+pos2rc(top)+"</b>"
    else:
        text=""

    label_move.label.set_markup(text)

label_move.label=None

#-----------------------------------------------------------------------------------------
