print(__name__)

import mod_winmain      as winmain
import mod_sizes        as size

from   mod_gtk_proxy    import *
from   mod_pos2rc       import *
from   mod_memo         import *
from   mod_rating       import *

from   mod_cell         import forw
from   mod_cell         import markmovecount


#-----------------------------------------------------------------------------------------
def load():
    amoeba="amoeba"+str(size.TABLESIZE)

    dlg=gtk.FileChooserDialog(
            "Load Amoeba File",
            winmain.window,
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
        print("illegal file format")
        return

    cells=content[1]
    rates=content[2]
    
    if( left(cells,1)!='{' or right(cells,1)!='}' ):
        print("illegal file format")
        return
    cells=cells[1:len(cells)-1]
    cells=cells.split(",") # VIGYAZZ: ''.split() -> ['']
    if( tail(cells)=='' ):
        cells.pop()
    for x,v in enumerate(cells):
        cells[x]=int(v)
    #print("cells",len(cells),cells)

    if( left(rates,1)!='{' or right(rates,1)!='}' ):
        print("illegal file format")
        return
    rates=rates[1:len(rates)-1]
    rates=rates.split(",")
    if( tail(cells)=='' ):
        cells.pop()
    for x,v in enumerate(cells):
        rates[x]=ratstr2numdat(rates[x])
    #print("rates",len(rates),rates)

    for x in range(len(cells)):
        #sorrend!
        rating_store( rates[x][0] )
        recalc_store( rates[x][1] )
        forw( cells[x] )

    markmovecount


#-----------------------------------------------------------------------------------------
def ratstr2numdat(rs):

    parpos=rs.find("(")
    if( parpos<0 ):
        rp=rs
        rpm=""
    else:
        rp=rs[0:parpos]
        rpm=rs[parpos+1:len(rs)-1]

    if( empty(rp) ):
        rp=None
    else:
        rp=rp.split("/")
        rp=(int(rp[0]),int(rp[1]))

    if( empty(rpm) ):
        rpm=None
    else:
        rpm=rpm.split(":")      #[rating/power,'rc']
        rpm0=rpm[0]
        rpm1=rpm[1]
        
        rpm0=rpm0.split("/")    #[rating,power]
        rpm0[0]=int(rpm0[0])
        rpm0[1]=int(rpm0[1])

        r=rpm0[0]
        p=rpm0[1]
        m=rc2pos(rpm1)
        rpm=(r,p,m)

    return rp,rpm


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
