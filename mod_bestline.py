print(__name__)

import mod_sizes        as size
import mod_cell         as cell
import mod_infolevel    as info

from  mod_pos2rc        import *


#-----------------------------------------------------------------------------------------
def label_bestline(txt,label=None):

    if( info.level<1 ):
        txt="" 

    if( label!=None ):
        label_bestline.label=label

    label=label_bestline.label
    if( size.CELLSIZE>56 ):
        label.set_markup("<b>"+txt+"</b>")
    else:
        label.set_markup(txt)


#-----------------------------------------------------------------------------------------
def update_bestline(depth,pos,val,bestline):

    bestline.insert(0,pos)

    if( depth==1 ):
        sp="<span color='#b8b8b8'>.</span>" # invisible hard space
        labtxt=sp+sp+"<span color='green'>("+str(val)+")</span>"+sp

        color=("'black'","'white'")
        cx=(0 if(cell.turn_x()) else 1)
        for pos in bestline:
            rc=pos2rc(pos)
            labtxt+=sp+"<span color="+color[cx]+">"+rc+"</span> "
            cx=(cx+1)%2
        

        if( abs(val)>9000 ):
            labtxt=labtxt.replace("green","red")
            if( val>0 ):
                labtxt+="<span color='black'>#</span>"
            else:
                labtxt+="<span color='white'>#</span>"

        label_bestline(labtxt)

    return bestline


#-----------------------------------------------------------------------------------------
