print(__name__)

import mod_sizes    as size
import mod_winmain  as winmain

from mod_gtk_proxy  import *
from mod_cell       import cell
from mod_cell       import getmovecount


#-----------------------------------------------------------------------------------------
def game_over():
    maxmove=size.MAXCELLS
    maxdraw=8
    if( getmovecount()<maxmove and cell.winner==0 and drawmeter()<maxdraw ):
        return False

    text=None
    if( cell.winner==1 ):
        print(text:="White won", end=", ")     
    elif( cell.winner==2 ):
        print(text:="Black won", end=", ")
    else:
        print(text:="Table is full, draw", end=", ")
    print("GAME OVER!")

    dialog = Gtk.MessageDialog(
                    transient_for=winmain.window,
                    flags=0,
                    message_type=Gtk.MessageType.ERROR,
                    buttons=Gtk.ButtonsType.CLOSE,
                    text="GAME OVER",
                    )

    dialog.format_secondary_text(text+"!")
    dialog.set_icon_name("dialog-error")
    dialog.run()
    dialog.destroy()
    
    return True


#-----------------------------------------------------------------------------------------
def drawmeter(x=None):
    return 0



#-----------------------------------------------------------------------------------------



        