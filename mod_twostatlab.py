print(__name__)


import mod_sizes as size
from mod_gtk_proxy      import gtk
from mod_draw_circle    import circle_image


#-----------------------------------------------------------------------------------------
class twostatelabel(gtk.HBox):

    red=(0.7,0,0)
    green=(0,0.7,0)
    grey=(0xb8/0x100,0xb8/0x100,0xb8/0x100,)

    image_red   = circle_image( int(size.CELLSIZE*0.6), red  , grey  )
    image_green = circle_image( int(size.CELLSIZE*0.6), green, grey  )

    def __init__(self,state,text1,text2):
        gtk.HBox.__init__(self)
        self.state=state
        self.image=None
        self.label=None
        self.active_state_text=text1
        self.passive_state_text=text2
        self.set_state(state)

    def get_state(self):
        return self.state

    def set_state(self,state):
        self.state=state

        if( not self.image==None ):
            self.remove(self.image)
            self.image=None

        if( not self.label==None ):
            self.remove(self.label)
            self.label=None

        if( self.state ):
            #print("green")
            self.label=gtk.Label(self.active_state_text)
            self.image=twostatelabel.image_green
        else:
            #print("red")
            self.label=gtk.Label(self.passive_state_text)
            self.image=twostatelabel.image_red

        self.pack_start(self.image,False,False,3)
        self.pack_start(self.label,False,False,3)


        self.show_all()
        

        # A GTK magatol csak akkor rajzolja ujra a widgetet,
        # amikor a program visszater a cb fuggvenybol.
        # Futas kozben igy lehet kikenyszeriteni az ujrarajzolast
        # (CCCGTK-ban erre kulon fuggveny van: gtk.main_stabilize):

        # elrontja a frissitest mashol
        # while(gtk.events_pending()):
        #    gtk.main_iteration()


#-----------------------------------------------------------------------------------------
