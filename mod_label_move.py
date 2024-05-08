print(__name__)


import  mod_winmain             as winmain

#-----------------------------------------------------------------------------------------
def label_move():
    label=winmain.lab_move
    mov=getmovecount()
    top=topcell()

    text="Last move: "
    if( top!=None ):
        text+="<b>"+str(mov)+":"+pos2rc(top)+"</b>"

    label.set_markup(text)


#-----------------------------------------------------------------------------------------
