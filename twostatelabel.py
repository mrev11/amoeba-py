

from gtk_proxy import gtk
from draw_circle import circle_image
from sizes import *


#-----------------------------------------------------------------------------------------
class twostatelabel(gtk.HBox):

    image_red   = circle_image( int(CELLSIZE*0.6), (0.7,0,0), (3/4,3/4,3/4)  )
    image_green = circle_image( int(CELLSIZE*0.6), (0,0.7,0), (3/4,3/4,3/4)  )

    def __init__(self,state,text1,text2):
        gtk.HBox.__init__(self)
        self._state=state
        self.image=None
        self.label=None
        self.active_state_text=text1
        self.passive_state_text=text2
        self.set_state(self._state)

    def set_state(self,state):
        self._state=not state
        
        if( not self.image==None ):
            self.remove(self.image)
            self.image=None

        if( not self.label==None ):
            self.remove(self.label)
            self.label=None
        
        if( self._state ):
            self.label=gtk.Label(self.passive_state_text)
            self.image=twostatelabel.image_red
        else:
            self.label=gtk.Label(self.active_state_text)
            self.image=twostatelabel.image_green

        self.pack_start(self.image,False,False,3)
        self.pack_start(self.label,False,False,3)
        
        self.show_all()
        #gtk.main_stabilize()
        

#-----------------------------------------------------------------------------------------
        