print(__name__)


from    mod_cell            import  getmovecount
from    mod_sizes           import  CELLSIZE
from    mod_draw_circle     import  circle_image
from    link                import  symtab

#-----------------------------------------------------------------------------------------
def label_turn():

    label=symtab.gui.lab_turn
    parent=label.get_parent()
    siblings=parent.get_children()

    if( len(siblings)>1 ):
        parent.remove(siblings[1])

    label.set_markup(" Turn:")
    mov=getmovecount()
    circl=label_turn.black if(mov%2==0) else label_turn.white
    parent.pack_start(circl,0,0,0)
    circl.show()


label_turn.black=circle_image(int(CELLSIZE*0.8),(0,0,0),(0xb8/256,0xb8/256,0xb8/256))
label_turn.white=circle_image(int(CELLSIZE*0.8),(1,1,1),(0xb8/256,0xb8/256,0xb8/256))


#-----------------------------------------------------------------------------------------
