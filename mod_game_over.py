print(__name__)

import time

import  mod_sizes       as size
import  mod_options     as opt

from    mod_gtk_proxy   import *
from    mod_cell        import winner
from    mod_cell        import getmovecount
from    mod_save        import savegame
from    mod_total_nodes import total_nodes

from link import symtab

#-----------------------------------------------------------------------------------------
def game_over():

    maxmove=size.MAXCELLS
    maxdraw=8
    if( getmovecount()<maxmove and winner()==0 and (opt.data.contplay<1 or drawmeter()<maxdraw) ):
        return False


    text=None
    if( winner()==1 ):
        print(text:="White won.")     
    elif( winner()==2 ):
        print(text:="Black won.")
    else:
        print(text:="Draw - table is near full.")

    total_nodes()

    if( 1<opt.data.contplay ):
        savegame()

    if( game_over.gamecount+1<opt.data.contplay ):
        time.sleep(3)
        symtab.gui.cb_new(None)        
        game_over.gamecount+=1
        drawmeter(0)
        return False

    dialog = Gtk.MessageDialog(
                    transient_for=symtab.gui.window,
                    flags=0,
                    message_type=Gtk.MessageType.ERROR,
                    buttons=Gtk.ButtonsType.CLOSE,
                    text="GAME OVER",
                    )

    dialog.format_secondary_text(text)
    dialog.set_icon_name("dialog-error")
    dialog.run()
    dialog.destroy()

    game_over.gamecount=0
    drawmeter(0)

    if( 0<opt.data.contplay ):
        opt.data.contplay=1

    
    return True

game_over.gamecount=0

#-----------------------------------------------------------------------------------------
def drawmeter(x=None):
    if( x!=None ):
        drawmeter.meter=x
    return drawmeter.meter
drawmeter.meter=0


#-----------------------------------------------------------------------------------------



        