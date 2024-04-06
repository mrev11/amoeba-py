print(__name__)

import hashlib

from   mod_gtk_proxy    import *
from   mod_version      import *
from   mod_memo         import *
from   mod_cell         import cell
import mod_sizes        as size
import mod_rating       as rating
import mod_winmain      as winmain

#-----------------------------------------------------------------------------------------
def save():
    content=data()
    filename=amofile(content)

    dlg=gtk.FileChooserDialog(
            "Save to Amoeba File", 
            winmain.window, 
            gtk.FileChooserAction.SAVE,
            (gtk.STOCK_CANCEL,gtk.ResponseType.CANCEL,gtk.STOCK_SAVE,gtk.ResponseType.OK))
    dlg.set_current_name(filename)

    response=dlg.run()
    filename=dlg.get_filename()
    dlg.destroy()

    if( filename ):
        savefile(filename,content)    

#-----------------------------------------------------------------------------------------
def savegame():
    content=data()
    filename=amofile(content)
    savefile(filename,content)    

        
#-----------------------------------------------------------------------------------------
def savefile(filename,content):
    print("SAVE TO",filename)
    memowrit(filename,content)


#-----------------------------------------------------------------------------------------
def amofile(content):
    fname="amoeba"+str(size.TABLESIZE)
    fname+="-"
    fname+=hashlib.md5(content.encode()).hexdigest()[0:8]
    return fname

#-----------------------------------------------------------------------------------------
def data():

    amoeba="amoeba"+str(size.TABLESIZE)

    cells=[]
    rates=[]
    rat=rating.data.rating[0:cell.moveforw]
    rec=rating.data.recalc[0:cell.moveforw]
    
    for x in range(len(rat)):
        cx=cell.movestack[x]
        cells.append(cx)
        rates.append(rating.rating_string(x)+rating.recalc_string(x))

    cells=str(cells)   
    rates=str(rates)   

    cells=transform(cells)
    rates=transform(rates)

    #print(cells)     
    #print(rates)     

    content=amoeba+"("+VERSION+")"+chr(10)
    content+=cells+chr(10)
    content+=rates+chr(10)
    
    if( cell.winner==1 ):
        content+="O"+chr(10)
    elif( cell.winner==2 ):
        content+="X"+chr(10)
    else:
        content+=" "+chr(10)

    return content


#-----------------------------------------------------------------------------------------
def transform(x):
    x=x.replace(' ','')
    x=x.replace("'",'')
    x=x.replace('[','{')
    x=x.replace(']','}')
    x=x.replace('n.a.','')
    return x


#-----------------------------------------------------------------------------------------
       