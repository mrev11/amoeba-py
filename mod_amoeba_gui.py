print(__name__)


import  sys
import  time

import  mod_options     as opt
import  mod_sizes       as size
import  mod_power       as power
import  mod_infolevel   as infolevel


from    mod_label_move  import *
from    mod_label_turn  import *
from    mod_label_rate  import *


from    mod_gtk_proxy   import *
from    mod_css         import *
from    mod_version     import *
from    mod_pow         import *
from    mod_pvalue      import *
from    mod_rating      import *

from    mod_draw_icon   import *
from    mod_draw_ctx    import *
from    mod_draw        import drawall
from    mod_draw        import drawcell
from    mod_draw        import drawtop
from    mod_draw        import drawalt
from    mod_draw        import stabilize
from    mod_draw        import circle_normal

from    mod_cell        import forw
from    mod_cell        import back
from    mod_cell        import getmovecount
from    mod_cell        import markmovecount
from    mod_cell        import figure
from    mod_cell        import topcell
from    mod_cell        import print_pattern
from    mod_cell        import winner
from    mod_cell        import randomize
from    mod_cell        import save         as cell_save
from    mod_cell        import restore      as cell_restore

from    mod_box         import *
from    mod_button      import *
from    mod_game_over   import *
from    mod_go          import *
from    mod_pos2rc      import *
from    mod_thinklabel  import *
from    mod_validpos    import *
from    mod_bestline    import label_bestline
from    mod_bestline    import bestline_format
from    mod_save        import save         as game_save
from    mod_load        import load         as game_load


from    link            import symtab

#-----------------------------------------------------------------------------------------
def semaphor():
    pass
semaphor.busy=False


#-----------------------------------------------------------------------------------------
def data():
    pass
data.bestnavig=False
data.beststack=[]
data.bestline=None
data.bestvalue=None
data.bestturn=None
data.besttop=None

#-----------------------------------------------------------------------------------------
def main_window():

    window=gtk.Window()
    symtab.gui.window=window
    window.set_title(VERSION)

    window.set_icon(amoeba_icon())
    window.connect("destroy",cb_destroy)
    window.connect("key-press-event",cb_key_press)
    window.connect("key-release-event",cb_key_release)

    window.set_border_width(16)
    window.set_resizable(False)
    window.set_position(1)

    # deprecated
    # wcolor=gdk.Color(0xb800,0xb800,0xb800)  #r,g,b
    # window.modify_bg(gtk.StateType.NORMAL,wcolor)

    # deprecated
    # wcolor=gdk.RGBA(0.72, 0.72, 0.72, 1) #r,g,b,alpha
    # window.override_background_color(gtk.StateType.NORMAL,wcolor)

    # https://shallowsky.com/blog/programming/styling-gtk3-with-css-python.html
    css_provider=gtk.CssProvider()
    loadcss(css_provider)
    screen=gdk.Screen.get_default()
    context=gtk.StyleContext()
    context.add_provider_for_screen(screen,css_provider,gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)



    vboxwin=gtk.VBox()
    window.add(vboxwin)
    hbox_head=hbox(vboxwin)
    hbox_body=hbox(vboxwin)
    hbox_foot=hbox(vboxwin)

    ##### head

    hbox_head.set_size_request(-1,32) # width,height (-1 unset)
    hbox_head.pack_start(gtk.Label(" Best line: "),False,False,0)
    hbox_best=hbox(hbox_head,False)
    symtab.gui.hbox_best=hbox_best

    ##### body

    vboxlef=vbox(hbox_body)
    vboxsep=vbox(hbox_body)
    vboxrig=vbox(hbox_body)


    ##### body-left

    drawing_area(area:=gtk.DrawingArea())
    vboxlef.pack_start(area,False,False,0)
    area.set_size_request(size.CELLSIZE*(size.TABLESIZE+1)+10,size.CELLSIZE*(size.TABLESIZE+1)+10)
    area.connect("draw",cb_draw)
    area.connect("button_press_event",cb_button_press)
    area.connect("button_release_event",cb_button_release)
    area.connect("motion_notify_event",cb_motion_notify)
    mask=area.get_events()

   #mask|=gdk.EventMask.POINTER_MOTION_MASK     #   4   GDK_POINTER_MOTION_MASK
    mask|=gdk.EventMask.BUTTON_PRESS_MASK       # 256   GDK_BUTTON_PRESS_MASK    (csak ez kell)
   #mask|=gdk.EventMask.BUTTON_RELEASE_MASK     # 512   GDK_BUTTON_RELEASE_MASK
    area.set_events(mask)


    ##### body-right

    butsiz=50

    sep=hbox(vboxrig,True)              # expand
    hbox_stat=hbox(vboxrig,False)       #;hbox_stat.set_size_request(-1,-1)
    hbox_stat.add(thinklabel())
    hbox_move=hbox(vboxrig,False)       #;hbox_move.set_size_request(-1,butsiz)
    hbox_back=hbox(vboxrig,False)       #;hbox_back.set_size_request(-1,butsiz)
    hbox_forw=hbox(vboxrig,False)       #;hbox_forw.set_size_request(-1,butsiz)
    hbox_demo=hbox(vboxrig,False)       #;hbox_demo.set_size_request(-1,butsiz)
    hbox_info=hbox(vboxrig,False,0,10)   #;hbox_info.set_size_request(-1,-1)
    hbox_calc=hbox(vboxrig,False)       #;hbox_calc.set_size_request(-1,butsiz)
    hbox_powr=hbox(vboxrig,False)       #;hbox_powr.set_size_request(-1,-1)
    sep=hbox(vboxrig,False)              ;sep.set_size_request(-1,20)
    hbox_new =hbox(vboxrig,False)       #;hbox_new .set_size_request(-1,butsiz)
    hbox_load=hbox(vboxrig,False)       #;hbox_load.set_size_request(-1,butsiz)
    hbox_save=hbox(vboxrig,False)       #;hbox_save.set_size_request(-1,butsiz)
    sep=hbox(vboxrig,True)              # expand

    hbox_move.add(button_with_mnemonic_from_stock("_Move","gtk-execute",cb_move))
    hbox_back.add(button_with_mnemonic_from_stock("_Back","gtk-go-back",cb_back))
    hbox_forw.add(button_with_mnemonic_from_stock("_Forward","gtk-go-forward",cb_forward))
    hbox_demo.add(button_with_mnemonic_from_stock("_Demo","gtk-execute",cb_demo))
    hbox_calc.add(button_with_mnemonic_from_stock("_Recalc","gtk-execute",cb_recalc))
    hbox_new.add (button_with_mnemonic_from_stock("_New","gtk-new",cb_new))
    hbox_load.add(button_with_mnemonic_from_stock("_Load","gtk-open",cb_load))
    hbox_save.add(button_with_mnemonic_from_stock("_Save","gtk-save",cb_save))

    hbox_info.add(check:=gtk.CheckButton.new_with_mnemonic("Info"))
    check.set_active(True)
    check.connect("clicked",cb_info)

    hbox_powr.add(combo:=gtk.ComboBoxText())
    combo.append_text(POW0)
    combo.append_text(POW1)
    combo.append_text(POW2)
    combo.append_text(POW3)
    combo.append_text(POW4)
    combo.append_text(POW5)
    combo.append_text(POW6)
    combo.append_text(POW7)
    combo.append_text(POW8)

    """
    # ugyanaz
    list=gtk.ListStore(str)
    list.append([POW0])
    list.append([POW1])
    list.append([POW2])
    list.append([POW3])
    list.append([POW4])
    list.append([POW5])
    list.append([POW6])
    list.append([POW7])
    list.append([POW8])
    hbox_powr.add(combo:=gtk.ComboBox.new_with_model(list)  )
    renderer=gtk.CellRendererText()
    combo.pack_start(renderer,expand=False)
    combo.add_attribute(renderer,"text",0)
    combo.set_popup_fixed_width(False)
    """

    combo.set_active(power.getpower())
    combo.connect("changed",cb_power)


    ##### foot

    hbox_foot.set_size_request(-1,56)

    vbox_move=vbox(hbox_foot,False)   # do not expand horizontally
    vbox_turn=vbox(hbox_foot,False)   # do not expand horizontally
    vbox_rate=vbox(hbox_foot)         # expand horizontally

    hbox_move=hbox(vbox_move)
    hbox_move.set_size_request(size.CELLSIZE*size.TABLESIZE*0.4,-1)
    hbox_move.pack_start(gtk.Label(" Last move: "),False,False,0)
    symtab.gui.hbox_move=hbox_move

    hbox_turn=hbox(vbox_turn)
    hbox_turn.set_size_request(size.CELLSIZE*size.TABLESIZE*0.3,-1)
    hbox_turn.pack_start(gtk.Label(" Turn: "),False,False,0)
    symtab.gui.hbox_turn=hbox_turn

    hbox_rate=hbox(vbox_rate)
    hbox_rate.set_size_request(-1,-1)
    hbox_rate.pack_start(gtk.Label(" Rate: "),False,False,0)
    symtab.gui.hbox_rate=hbox_rate

    label_bestline()
    label_move()
    label_turn()
    label_rate()

    return window

#-----------------------------------------------------------------------------------------
def cb_destroy(window=None):
    gtk.main_quit()
    sys.exit()


#-----------------------------------------------------------------------------------------
def cb_draw(area,context):
    #print("DRAW",area,context)
    cairo_context(context)
    drawall()


#-----------------------------------------------------------------------------------------
def cb_key_press(window,event):

    #print("CB_KEY_PRESS",window,event)
    #print("KEYVAL",event.keyval)
    #sys.stdout.flush()

    if(semaphor.busy):
        return None

    if( data.bestnavig==False ):
        # navigáció a teljes játszmában

        if( event.keyval == gdk.KEY_Escape  ):
            gtk.main_quit()
            sys.exit()

        elif( event.keyval == gdk.KEY_Left  ):
            cb_back(None)

        elif( event.keyval == gdk.KEY_Right ):
            cb_forward(None)

        elif( event.keyval == gdk.KEY_Home ):
            cb_new(None)

        elif( event.keyval == gdk.KEY_End ):
            while( forw() ):
                pass
            drawtop()
            stabilize()
            label_move()
            label_turn()
            label_rate()
            label_bestline()

        elif( event.keyval==gdk.KEY_Shift_L or event.keyval==gdk.KEY_Shift_R ):
            data.bestnavig=True
            if( len(bestline_array())>0 ):
                cell_save()
                data.bestline=bestline_array()[:]
                data.bestvalue=recalc_value()
                if( data.bestvalue==None ):
                    data.bestvalue=rating_value()
                data.bestturn=(0 if(turn_x()) else 1)
                data.besttop=topcell()
                xb=back()
                drawcell(xb)
                circle_normal(getmovecount())
                forw(data.bestline[0])
                drawtop()
                data.beststack.append(data.bestline[0])
                label_bestline(bestline_format(data.bestline,data.bestvalue,data.bestturn,0))
                stabilize()

    else:
        # navigáció data.bestline-ban

        if( event.keyval == gdk.KEY_Right ):
            cb_bestright()

        elif( event.keyval == gdk.KEY_Left  ):
            cb_bestleft()


#-----------------------------------------------------------------------------------------
def cb_bestright():
    if( data.bestline!=None  and  len(data.beststack)<len(data.bestline) ):
        drawcell(topcell())
        if( not forw(data.bestline[len(data.beststack)]) ):
            raise Exception("bestline push error")
        drawtop()
        data.beststack.append(data.bestline[len(data.beststack)])
        label_bestline(bestline_format(data.bestline,data.bestvalue,data.bestturn,len(data.beststack)-1))
        stabilize()


#-----------------------------------------------------------------------------------------
def cb_bestleft():
    if( len(data.beststack)>1 ):
        xb=back()
        xp=data.beststack.pop()
        if( xb!=xp ):
            raise Exception("bestline pop error")
        drawcell(xb)
        drawtop()
        label_bestline(bestline_format(data.bestline,data.bestvalue,data.bestturn,len(data.beststack)-1))
        stabilize()

#-----------------------------------------------------------------------------------------
def cb_key_release(window,event):

    #print("CB_KEY_RELEASE",window,event)
    #print("KEYVAL",event.keyval)
    #sys.stdout.flush()

    if(semaphor.busy):
        return None

    if( event.keyval==gdk.KEY_Shift_L or event.keyval==gdk.KEY_Shift_R ):
        data.bestnavig=False
        if( data.bestline!=None and len(data.bestline)>0 ):
            circle_normal(-1)

            while( len(data.beststack)>0 ):
                xb=back()
                xp=data.beststack.pop()
                assert xb==xp, repr([xb,xp]) 
                drawcell(xb)

                # stabilize nem hivhato a ciklusban
                # mert a rajzolas kulon szalat indit
                # es osszekeverednek az adatok

            forw(data.besttop)
            drawtop()
            label_bestline(bestline_format(data.bestline,data.bestvalue,data.bestturn,None))
            data.bestline=None
            data.bestvalue=None
            data.bestturn=None
            data.besttop=None
            stabilize()
            cell_restore()
            

#-----------------------------------------------------------------------------------------
def cb_button_press(area,event):
    if( data.bestnavig ):
        return None

    if(semaphor.busy):
        return None

    #print("BUTTON_PRESS",area,event)

    if( pos:=validpos(event) ): # pos: (but,x,y) or None
        but,x,y=pos
        cx=y*size.TABLESIZE+x

        if( but==1 ): # left
            if( not game_over() ):
                forw(cx)
                markmovecount()
                rating_store() #delete
                recalc_store() #delete
                drawtop()
                label_move()
                label_turn()
                label_rate()
                bestline_store([])
                stabilize()
                if( winner()==0 ):
                    cb_move()

        elif( but==3 ): # right
            print_pattern(cx)
            print()
            sys.stdout.flush()


#-----------------------------------------------------------------------------------------
def cb_button_release(drawing_area,event):
    #nem jon ide (maszkolva)
    print("BUTTON_RELEASE")
    pass


#-----------------------------------------------------------------------------------------
def cb_motion_notify(drawing_area,e):
    #nem jon ide (maszkolva)
    print("MOTION_NOTIFY",drawing_area,e)
    pass


#-----------------------------------------------------------------------------------------
def cb_move(button=None):
    if( data.bestnavig ):
        return None

    if(semaphor.busy):
        return None

    semaphor.busy=True

    #print("MOVE",button)
    cp=(0<=opt.data.contplay  or button!=None)
    while( cp and not game_over() ):

        if( getmovecount()==0 ):
            randomize()
        elif( getmovecount()==1 ):
            randomize(topcell())

        thinklabel(False)
        drawing_area().set_sensitive(False)
        go_move()
        drawing_area().set_sensitive(True)
        thinklabel(True)
        markmovecount()
        label_move()
        label_turn()
        label_rate()

        cp=(1<=opt.data.contplay)

    semaphor.busy=False


#-----------------------------------------------------------------------------------------
def cb_demo(button):
    if( data.bestnavig ):
        return None

    if( game_over() ):
        return None

    hbox=button.get_children()[0]
    but=hbox.get_children()[0]
    lab=hbox.get_children()[1]

    cb_demo.demo=not cb_demo.demo
    if( cb_demo.demo ):
        lab.set_text("_Stop")
        lab.set_use_underline(True)

    while( cb_demo.demo and not game_over() ):
        if( getmovecount()==0 ):
            randomize()
        elif( getmovecount()==1 ):
            randomize(topcell())

        thinklabel(False)
        drawing_area().set_sensitive(False)
        go_move()
        drawing_area().set_sensitive(True)
        thinklabel(True)
        markmovecount()
        label_move()
        label_turn()
        label_rate()

    cb_demo.demo=False
    lab.set_text("_Demo")
    lab.set_use_underline(True)

cb_demo.demo=False


#-----------------------------------------------------------------------------------------
def cb_back(button):

    if(semaphor.busy):
        return None

    if( data.bestnavig ):
        cb_bestleft()
        return None

    #print("BACK",button)
    if( (cx:=back())!=None ):
        drawcell(cx)
        drawtop()

    label_move()
    label_turn()
    label_rate()
    label_bestline()
    stabilize()


#-----------------------------------------------------------------------------------------
def cb_forward(button):

    if(semaphor.busy):
        return None

    if( data.bestnavig ):
        cb_bestright()
        return None

    #print("FORWARD",button)
    forw()
    drawtop()
    label_move()
    label_turn()
    label_rate()
    label_bestline()
    stabilize()

#-----------------------------------------------------------------------------------------
def cb_recalc(button):
    if( data.bestnavig ):
        return None

    if(semaphor.busy):
        return None
    semaphor.busy=True

    #print("RECALC",button)
    thinklabel(False)
    drawing_area().set_sensitive(False)
    go_recalc()
    drawing_area().set_sensitive(True)
    thinklabel(True)
    label_move()
    label_turn()
    label_rate()

    semaphor.busy=False

#-----------------------------------------------------------------------------------------
def cb_new(button=None):

    if( data.bestnavig ):
        return None

    if(semaphor.busy and button!=None ):
        return None

    #print("NEW",button)

    while( (cx:=back())!=None ):
        drawcell(cx)
    drawmeter(0)

    label_move()
    label_turn()
    label_rate()
    label_bestline("")
    stabilize()


#-----------------------------------------------------------------------------------------
def cb_load(button):

    if( data.bestnavig ):
        return None

    if(semaphor.busy):
        return None
    #print("LOAD",button)

    #cb_new() elhalasztva
    game_load()
    drawtop()
    stabilize()
    label_move()
    label_turn()
    label_rate()
    label_bestline()


#-----------------------------------------------------------------------------------------
def cb_save(button):

    if( data.bestnavig ):
        return None

    if(semaphor.busy):
        return None
    #print("SAVE",button)
    game_save()


#-----------------------------------------------------------------------------------------
def cb_info(check):
    print("INFO",check.get_active())

    if( check.get_active() ):
        infolevel.level=1
        label_bestline.label.show()
    else:
        infolevel.level=0
        label_bestline.label.hide()

#-----------------------------------------------------------------------------------------
def cb_power(combo):
    print("POWER",combo.get_active_text())
    power.setpower(combo.get_active_text())
    sys.stdout.flush()


#-----------------------------------------------------------------------------------------

