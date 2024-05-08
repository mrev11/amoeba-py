print(__name__)


import  mod_sizes           as size
import  mod_winmain         as winmain

from    mod_draw_circle     import circle_image


#-----------------------------------------------------------------------------------------
def label_turn():

    label=main_window.lab_turn
    parent=label.get_parent()
    siblings=parent.get_children()

    if( len(siblings)>1 ):
        parent.remove(siblings[1])

    label.set_markup("Turn:")
    mov=getmovecount()
    circl=label_turn.black if(mov%2==0) else label_turn.white
    parent.pack_start(circl,0,0,0)
    circl.show()


label_turn.black=circle_image(size.CELLSIZE,(0,0,0),(0xb8/256,0xb8/256,0xb8/256))
label_turn.white=circle_image(size.CELLSIZE,(1,1,1),(0xb8/256,0xb8/256,0xb8/256))


#-----------------------------------------------------------------------------------------
