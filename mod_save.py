print(__name__)

import sys
import zlib

from    mod_gtk_proxy   import  *
from    mod_version     import  *
from    mod_memo        import  *
from    mod_rating      import  *

from    mod_cell        import  winner
from    mod_cell        import  spiral
from    mod_cell        import  getmovecount
from    mod_cell        import  movestack
from    mod_pos2rc      import  pos2rc
from    link            import  symtab

import  mod_sizes       as      size

#-----------------------------------------------------------------------------------------
def save():

    filename=uniquename()

    dlg=gtk.FileChooserDialog(
            "Save to Amoeba File", 
            symtab.gui.window, 
            gtk.FileChooserAction.SAVE,
            (gtk.STOCK_CANCEL,gtk.ResponseType.CANCEL,gtk.STOCK_SAVE,gtk.ResponseType.OK))
    dlg.set_current_name(filename)

    amoeba="amoeba"+str(size.TABLESIZE)
    amofilt=gtk.FileFilter()
    amofilt.set_name("Amoeba files")
    amofilt.add_pattern(amoeba+"*")
    dlg.add_filter(amofilt)

    allfilt=gtk.FileFilter()
    allfilt.set_name("All files")
    allfilt.add_pattern("*")
    dlg.add_filter(allfilt)

    response=dlg.run()
    filename=dlg.get_filename()
    dlg.destroy()
    if( response==Gtk.ResponseType.OK ):
        savefile(filename)    


#-----------------------------------------------------------------------------------------
def savegame(): # mentes dialog nelkul
    filename=uniquename()
    savefile(filename) 
    return filename   

        
#-----------------------------------------------------------------------------------------
def savefile(filename):
    print("SAVE TO",filename)
    sys.stdout.flush()

    content="amoeba"+str(size.TABLESIZE)+"("+VERSION+")"
    content+=chr(10)

    content+=str(spiral(0))
    for n in range(1,size.TABLESIZE*size.TABLESIZE):
        content+=","+str(spiral(n))
    content+=chr(10)

    for n in range(getmovecount()):
        cellid=movestack(n)
        move=pos2rc(cellid)
        rate=rating_string(n+1)
        calc=recalc_string(n+1)
        line=bestline_string(n+1)
        
        content+=str(n+1)+","+move
        if( len(rate)>0 or len(calc)>0 or len(line)>0  ):
            content+=","+rate
        if( len(calc)>0 or len(line)>0  ):
            content+=","+calc
        if( len(line)>0  ):
            content+=","+line
            
        content+=chr(10)

    if( winner()==1 ):
        content+='O'
    elif( winner()==2 ):
        content+='X'
    else:
        content+=' '

    memowrit(filename,content)


#-----------------------------------------------------------------------------------------
def uniquename():
    amoeba="amoeba"+str(size.TABLESIZE)
    game=""
    for n in range(getmovecount()):
        game+=pos2rc(movestack(n))
    for n in range(size.MAXCELLS):
        game+=str(spiral(n))
    next
    return amoeba+"-"+f"{zlib.crc32(game.encode()):08x}"


#-----------------------------------------------------------------------------------------
       