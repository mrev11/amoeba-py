print(__name__)

import time

import  mod_sizes       as size
import  mod_options     as opt
import  mod_winmain     as winmain

from    mod_gtk_proxy  import *
from    mod_cell       import cell
from    mod_cell       import getmovecount
from    mod_save       import savegame


#-----------------------------------------------------------------------------------------
def game_over():

    maxmove=size.MAXCELLS
    maxdraw=4
    if( getmovecount()<maxmove and cell.winner==0 and (not opt.data.contplay or drawmeter()<maxdraw) ):
        return False


    text=None
    if( cell.winner==1 ):
        print(text:="White won.")     
    elif( cell.winner==2 ):
        print(text:="Black won.")
    else:
        print(text:="Draw - table is near full.")

    if( opt.data.contplay ):
        savegame()

    if( opt.data.contplay>1 ):
        if(game_over.new==None):
            from mod_amoeba_gui import cb_new
            game_over.new=cb_new
            #print("from mod_amoeba_gui import cb_new")
        game_over.new(None)
        opt.data.contplay-=1
        time.sleep(5)
        return False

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

game_over.new=None

#-----------------------------------------------------------------------------------------
def drawmeter(x=None):
    if( x!=None ):
        drawmeter.meter=x
    return drawmeter.meter
drawmeter.meter=0


#-----------------------------------------------------------------------------------------



        