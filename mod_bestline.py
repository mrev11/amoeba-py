print(__name__)

from    mod_gtk_proxy   import  *

import  mod_sizes       as size
import  mod_infolevel   as info

from    mod_cell        import  turn_x
from    mod_cell        import  turn_o
from    mod_pos2rc      import  *
from    mod_rating      import  *
from    link            import  symtab


#-----------------------------------------------------------------------------------------
def label_bestline(line=None):

    hbox_best=symtab.gui.hbox_best

    if( label_bestline.label==None ):
        label_bestline.label=gtk.Label()
        hbox_best.pack_start(label_bestline.label,False,False,0)

    if( line==None ):
        if( len(v:=recalc_string())>0 ):
            v=int(v.split("/")[0])
        elif( len(v:=rating_string())>0 ):
            v=int(v.split("/")[0])
        else:
            v=0

        if( len(line:=bestline_array())>0 ):
            turn=(0 if(turn_x()) else 1)
            line=bestline_format(line,v,turn)
        else:
            line=""

    if( size.CELLSIZE<40 ):
        line="<small>"+line+"</small>"

    label_bestline.label.set_markup(line)


label_bestline.label=None



#-----------------------------------------------------------------------------------------
def bestline_format(bestline,val,turn,big=None):

    labtxt=None

    if( bestline!=None and len(bestline)>0 and val!=None ):  
        sp="<span color='#b8b8b8'>.</span>"
        labtxt=sp+"<span color='green'>("+str(val)+")</span>"+sp
    
        for x,m in enumerate(bestline):
            rc=pos2rc(m)
            if( x==big ):
                rc='<big><big><b>'+rc+'</b></big></big>'
            turn=turn%2
            if( turn==0 ):
                labtxt+=" <span color='white'>"+rc+"</span> "
            else:
                labtxt+=" <span color='black'>"+rc+"</span> "
            turn+=1
    
        if( abs(val)>9000 ):
            labtxt=labtxt.replace("green","red")
            if( val>0 ):
                labtxt+="<span color='black'>#</span>"
            else:
                labtxt+="<span color='white'>#</span>"

    return labtxt



#-----------------------------------------------------------------------------------------
def update_bestline(depth,pos,val,bestline):

    bestline.insert(0,pos)

    if( depth==1 ):
        sp="<span color='#b8b8b8'>.</span>" # invisible hard space
        labtxt=sp+sp+"<span color='green'>("+str(val)+")</span>"+sp

        color=("'black'","'white'")
        cx=(0 if(turn_x()) else 1)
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
