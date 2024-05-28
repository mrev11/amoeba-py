print(__name__)

from    mod_cell    import  topcell
from    mod_cell    import  getmovecount
from    mod_pos2rc  import  pos2rc
from    link        import  symtab

#-----------------------------------------------------------------------------------------
def label_move():
    label=symtab.gui.lab_move
    mov=getmovecount()
    top=topcell()

    text=" Last move: "
    if( top!=None ):
        text+="<b>"+str(mov)+":"+pos2rc(top)+"</b>"

    label.set_markup(text)


#-----------------------------------------------------------------------------------------
