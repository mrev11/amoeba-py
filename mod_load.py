print(__name__)

import sys

import mod_sizes        as size

from   mod_gtk_proxy    import *
from   mod_pos2rc       import *
from   mod_memo         import *
from   mod_rating       import *

from   mod_cell         import forw
from   mod_cell         import markmovecount
from   mod_cell         import cell

from link import symtab

#-----------------------------------------------------------------------------------------
def load():
    amoeba="amoeba"+str(size.TABLESIZE)

    dlg=gtk.FileChooserDialog(
            "Load Amoeba File",
            symtab.gui.window,
            gtk.FileChooserAction.OPEN,
            (gtk.STOCK_CANCEL,gtk.ResponseType.CANCEL,gtk.STOCK_OPEN,gtk.ResponseType.OK))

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
    if( filename ):
        loadfile( filename )

#-----------------------------------------------------------------------------------------
def loadfile(filename):

    amoeba="amoeba"+str(size.TABLESIZE)

    print("LOAD FROM",filename)
    sys.stdout.flush()
    content=memoread(filename)

    if( len(content)<=0 ):
        print( "read failed")
        return

    if( not content.startswith(amoeba) ):
        print("not an '"+amoeba+"' file")
        return

    content=content.replace(chr(13),'')
    content=content.split(chr(10))

    if( len(content)<3 ):
        print("illegal file format1")
        return

    if( content[0].find(amoeba)<0 ):
        print("illegal file format2")
        return


    if( not hasattr(loadfile,"new") ):
        from mod_amoeba_gui import cb_new
        #print("from mod_amoeba_gui import cb_new")
        loadfile.new=cb_new
    loadfile.new()

    sp=content[1].split(",")
    for x,v in enumerate(sp):
        cell.spiral[x]=int(sp[x])
   

    for x in range(2,len(content)-1):
        line=content[x].split(",")

        if( len(line)>=2 ):
            forw( rc2pos(line[1]) )

        if( len(line)>=3 ):
            rating_store( line[2] )

        if( len(line)>=4 ):
            recalc_store( line[3] )

        if( len(line)>=5 ):
            line=line[4:]
            for x,v in enumerate(line):
                line[x]=rc2pos(v)
            bestline_store(line)



#-----------------------------------------------------------------------------------------
def empty(x):
    return len(x)<=0

#-----------------------------------------------------------------------------------------
def left(x,n):
    return x[0:n]

#-----------------------------------------------------------------------------------------
def right(x,n):
    return x[len(x)-n:]

#-----------------------------------------------------------------------------------------
def tail(list):
    t=None
    l=len(list)
    if( l>0 ):
        t=list[l-1]
    return t
    
#-----------------------------------------------------------------------------------------
