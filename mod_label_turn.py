print(__name__)


from    mod_cell            import  getmovecount
from    mod_sizes           import  CELLSIZE
from    mod_draw_circle     import  circle_image
from    link                import  symtab

#-----------------------------------------------------------------------------------------
def label_turn():

    hbox_turn=symtab.gui.hbox_turn

    if( label_turn.image!=None ):
        hbox_turn.remove(label_turn.image)

    if( getmovecount()%2==0 ):
        label_turn.image=label_turn.black
    else:
        label_turn.image=label_turn.white

    hbox_turn.pack_start(label_turn.image,False,False,0)
    hbox_turn.show_all()


label_turn.image=None
label_turn.black=circle_image(int(CELLSIZE*0.8),(0,0,0),(0xb8/256,0xb8/256,0xb8/256))
label_turn.white=circle_image(int(CELLSIZE*0.8),(1,1,1),(0xb8/256,0xb8/256,0xb8/256))


#-----------------------------------------------------------------------------------------
