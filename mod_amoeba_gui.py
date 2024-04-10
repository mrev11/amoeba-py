print(__name__)

import sys
import time

import mod_options      as opt
import mod_sizes        as size
import mod_power        as power
import mod_winmain      as winmain
import mod_infolevel    as infolevel

from mod_gtk_proxy      import *
from mod_css            import *
from mod_version        import *
from mod_pow            import *
from mod_pvalue         import *
from mod_rating         import *

from mod_draw_icon      import *
from mod_draw_ctx       import *
from mod_draw           import drawall
from mod_draw           import drawcell
from mod_draw           import drawtop
from mod_draw           import drawalt
from mod_draw           import stabilize
from mod_draw           import invalidate

from mod_cell           import cell
from mod_cell           import forw
from mod_cell           import back
from mod_cell           import getmovecount
from mod_cell           import markmovecount
from mod_cell           import figure
from mod_cell           import topcell

from mod_box            import *
from mod_button         import *
from mod_game_over      import *
from mod_go             import *
from mod_pos2rc         import *
from mod_thinklabel     import *
from mod_validpos       import *
from mod_bestline       import label_bestline
from mod_save           import save
from mod_load           import load


def semaphor():
    pass
semaphor.busy=False

#-----------------------------------------------------------------------------------------
def main_window():

    winmain.window=(window:=gtk.Window())
    window.set_title(VERSION)
    window.set_icon(amoeba_icon())
    window.connect("destroy",cb_destroy)
    window.connect("key-press-event",cb_key_press)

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

    hboxwin=gtk.HBox()
    window.add(hboxwin)
    vboxlef=vbox(hboxwin)
    vboxsep=vbox(hboxwin)
    vboxrig=vbox(hboxwin)


    #=============================
    # vboxlef
    #=============================

    hbox_bestline=hbox(vboxlef)
    hbox_bestline.set_size_request(-1,-1) # width,height (-1 unset)
    hbox_bestline.pack_start(lab:=gtk.Label(),0,0,0)
    space="<span color='#b8b8b8'>_</span>"
    lab.set_text(space*2+"Best line:")
    lab.set_xalign(0.1)
    lab.set_use_markup(True)

    hbox_bestline.pack_start(lab:=gtk.Label(),1,1,0)
    lab.set_xalign(0.0)
    lab.set_use_markup(True)
    label_bestline("",lab)

    hbox_table=hbox(vboxlef)
    hbox_table.add(area:=gtk.DrawingArea())
    area.set_size_request(size.CELLSIZE*(size.TABLESIZE+1)+20,size.CELLSIZE*(size.TABLESIZE+1)+20)
    area.connect("draw",cb_draw)
    area.connect("button_press_event",cb_button_press)
    area.connect("button_release_event",cb_button_release)
    area.connect("motion_notify_event",cb_motion_notify)
    mask=area.get_events()

   #mask|=gdk.EventMask.POINTER_MOTION_MASK     #   4   GDK_POINTER_MOTION_MASK
    mask|=gdk.EventMask.BUTTON_PRESS_MASK       # 256   GDK_BUTTON_PRESS_MASK    (csak ez kell)
   #mask|=gdk.EventMask.BUTTON_RELEASE_MASK     # 512   GDK_BUTTON_RELEASE_MASK
    area.set_events(mask)

    hbox_foot=hbox(vboxlef)
    vbox_move=vbox(hbox_foot)
    vbox_turn=vbox(hbox_foot)
    vbox_rate=vbox(hbox_foot)
    main_window.hlab_move=hbox(vbox_move)
    main_window.hlab_turn=hbox(vbox_turn)
    main_window.hlab_rate=hbox(vbox_rate)
    label_move()
    label_turn()
    label_rate()


    #=============================
    # vboxsep
    #=============================

    vboxsep.set_size_request(0,-1)


    #=============================
    # vboxrig
    #=============================

    hbox_sep0=hbox(vboxrig,False)
    hbox_stat=hbox(vboxrig,False)
    hbox_stat.add(thinklabel())


    hbox_sep1=hbox(vboxrig,False)
    hbox_move=hbox(vboxrig,False)
    hbox_back=hbox(vboxrig,False)
    hbox_forw=hbox(vboxrig,False)
    hbox_sep2=hbox(vboxrig,False)
    hbox_info=hbox(vboxrig,False)
    hbox_calc=hbox(vboxrig,False)
    hbox_powr=hbox(vboxrig,False)
    hbox_sep3=hbox(vboxrig,False)
    hbox_new =hbox(vboxrig,False)
    hbox_load=hbox(vboxrig,False)
    hbox_save=hbox(vboxrig,False)
    hbox_fill=hbox(vboxrig,False)

    butsiz=50
    hbox_sep0.set_size_request(-1,20)
    hbox_stat.set_size_request(-1,20)
    hbox_sep1.set_size_request(-1,20)
    hbox_move.set_size_request(-1,butsiz)
    hbox_back.set_size_request(-1,butsiz)
    hbox_forw.set_size_request(-1,butsiz)
    hbox_sep2.set_size_request(-1,20)
    hbox_info.set_size_request(-1,20)
    hbox_calc.set_size_request(-1,butsiz)
    hbox_powr.set_size_request(-1,20)
    hbox_sep3.set_size_request(-1,20)
    hbox_new .set_size_request(-1,butsiz)
    hbox_load.set_size_request(-1,butsiz)
    hbox_save.set_size_request(-1,butsiz)
    hbox_fill.set_size_request(-1,-1)


    hbox_move.add(button_with_mnemonic_from_stock("_Move","gtk-execute",cb_move))
    hbox_back.add(button_with_mnemonic_from_stock("_Back","gtk-go-back",cb_back))
    hbox_forw.add(button_with_mnemonic_from_stock("_Forward","gtk-go-forward",cb_forward))
    hbox_calc.add(button_with_mnemonic_from_stock("_Recalc","gtk-execute",cb_recalc))
    hbox_new.add(button_with_mnemonic_from_stock("_New","gtk-new",cb_new))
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

    return window

#-----------------------------------------------------------------------------------------
def cb_destroy(window=None):
    gtk.main_quit()
    sys.exit()


#-----------------------------------------------------------------------------------------
def cb_draw(area,context):
    #print("DRAW",area,context)
    drawing_area(area)
    cairo_context(context)
    drawall()
    if( cb_draw.firstrun ):
        cb_draw.firstrun=False
        drawtop()

cb_draw.firstrun=True


#-----------------------------------------------------------------------------------------
def cb_key_press(window,event):
    #print("CB_KEY_PRESS",window,event)
    #print("KEYVAL",event.keyval)

    if(semaphor.busy):
        return None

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
        drawall()
        drawtop()
        label_move()
        label_turn()
        label_rate()
        invalidate()

#-----------------------------------------------------------------------------------------
def cb_button_press(area,event):
    if(semaphor.busy):
        return None

    #print("BUTTON_PRESS",area,event)

    if( pos:=validpos(event) ):
        but,x,y=pos
        cx=y*size.TABLESIZE+x

        if( game_over() ):
            pass

        elif( but==1 ): #left
            rating_store() #delete
            recalc_store() #delete
            forw(cx)
            drawtop()
            label_move()
            label_turn()
            label_rate()
            invalidate()
            markmovecount()
            if( cell.winner==0 ):
                cb_move()

        elif( but==3 ): #right
            cell.cells[cx].outc()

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
    if(semaphor.busy):
        return None

    semaphor.busy=True

    #print("MOVE",button)
    cp=1 # egyszer mindenkepp

    while( cp and not game_over() ):

        if( getmovecount()==0 ):
            cell.randomize()
        elif( getmovecount()==1 ):
            cell.randomize(topcell())

        thinklabel(False)
        drawing_area().set_sensitive(False)
        go_move()
        drawing_area().set_sensitive(True)
        thinklabel(True)
        markmovecount()
        label_move()
        label_turn()
        label_rate()

        cp=opt.data.contplay

    semaphor.busy=False


#-----------------------------------------------------------------------------------------
def cb_back(button):
    if(semaphor.busy):
        return None

    #print("BACK",button)
    if( (cx:=back())!=None ):
        drawcell(cx)
        drawtop()

    label_move()
    label_turn()
    label_rate()
    invalidate()
    #stabilize()


#-----------------------------------------------------------------------------------------
def cb_forward(button):
    if(semaphor.busy):
        return None

    #print("FORWARD",button)
    forw()
    drawtop()
    label_move()
    label_turn()
    label_rate()
    invalidate()
    #stabilize()

#-----------------------------------------------------------------------------------------
def cb_recalc(button):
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
    if(semaphor.busy and button!=None ):
        return None

    #print("NEW",button)

    while( (cx:=back())!=None ):
        drawcell(cx)
    drawmeter(0)

    label_bestline("")
    label_move()
    label_turn()
    label_rate()
    invalidate()


#-----------------------------------------------------------------------------------------
def cb_load(button):
    if(semaphor.busy):
        return None
    #print("LOAD",button)

    cb_new()
    load()
    drawall()
    drawtop()
    label_bestline("")
    label_move()
    label_turn()
    label_rate()


#-----------------------------------------------------------------------------------------
def cb_save(button):
    if(semaphor.busy):
        return None
    #print("SAVE",button)
    save()


#-----------------------------------------------------------------------------------------
def cb_info(check):
    print("INFO",check.get_active())

    if( check.get_active() ):
        infolevel.level=1
    else:
        infolevel.level=0


#-----------------------------------------------------------------------------------------
def cb_power(combo):
    print("POWER",combo.get_active_text())
    power.setpower(combo.get_active_text())


#-----------------------------------------------------------------------------------------
def label_move():

    hlab=main_window.hlab_move
    mov=getmovecount()
    top=topcell()

    children=hlab.get_children()
    if( len(children)==0 ):
        hlab.pack_start(gtk.Label("Last move:"),0,0,14)
        hlab.pack_start(label:=gtk.Label("move"),0,0,0)
        label.set_size_request(60,-1)
        label.set_xalign(0.1)
        children=hlab.get_children()

    label=children[1]
    x="" if(top==None) else ":"+pos2rc(top)
    label.set_markup( "<b>"+str(mov)+x+"</b>" )

#-----------------------------------------------------------------------------------------
def label_turn():

    hlab=main_window.hlab_turn
    mov=getmovecount()

    children=hlab.get_children()
    if( len(children)==0 ):
        hlab.pack_start(gtk.Label(""),0,0,10) #indent
        hlab.pack_start(gtk.Label("Turn:"),0,0,10)
        hlab.pack_start(gtk.Label("circle"),0,0,0)
        children=hlab.get_children()

    circl=children[2]
    hlab.remove(circl)
    circl=label_turn.black if(mov%2==0) else label_turn.white
    hlab.pack_start(circl,0,0,0)
    circl.show()


label_turn.black=circle_image(size.CELLSIZE,(0,0,0),(0xb8/256,0xb8/256,0xb8/256))
label_turn.white=circle_image(size.CELLSIZE,(1,1,1),(0xb8/256,0xb8/256,0xb8/256))


#-----------------------------------------------------------------------------------------
def label_rate():

    #print("rating>",rating_string())
    #print("recalc>",recalc_string())

    hlab=main_window.hlab_rate
    rp=rating_string()

    children=hlab.get_children()
    if( len(children)==0 ):
        hlab.pack_start(gtk.Label(""),0,0,10) #indent
        hlab.pack_start(gtk.Label("Rating:"),0,0,10)
        hlab.pack_start(gtk.Label("e"),0,0,0)
        children=hlab.get_children()
        label=children[2]
        label.set_size_request(120,-1)
        label.set_xalign(0.1)
    label=children[2]

    rating=rating_string()
    recalc=recalc_string()

    if( len(recalc)>0 ):
        r=recalc_load()[0]
        if( abs(r)>PVALUE_INFIN-100 ):
            recalc="<span color='red'>"+recalc+"</span>"
        else:
            recalc="<span color='green'>"+recalc+"</span>"
        recalc="<span color='#b8b8b8'>!</span>"+recalc # invisible !

    label.set_markup( "<b>"+rating+recalc+"</b>" )

#-----------------------------------------------------------------------------------------

