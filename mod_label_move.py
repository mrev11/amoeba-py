print(__name__)


from link import symtab

#-----------------------------------------------------------------------------------------
def label_move():
    label=symtab.gui.lab_move
    mov=symtab.cell.getmovecount()
    top=symtab.cell.topcell()

    text=" Last move: "
    if( top!=None ):
        text+="<b>"+str(mov)+":"+symtab.pos2rc.pos2rc(top)+"</b>"

    label.set_markup(text)


#-----------------------------------------------------------------------------------------
