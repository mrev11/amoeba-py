#!/bin/python

from gtk_proxy  import gtk
from gtk_proxy  import gdk


from version    import *
from sizes      import *
from pow        import *
from pvalue     import *

import draw_icon

from draw_ctx   import drawing_area
from draw_ctx   import cairo_context
from draw       import drawall
from draw       import drawcell
from draw       import drawtop
from draw       import drawclean

from cell       import cell
from cell       import forw
from cell       import back
from cell       import movecount
from cell       import markmovecount
from cell       import figure
from cell       import topcell


from game_over  import *
from thinklabel import *
from envparam   import *
from pos2rc     import *
from go         import *



#-----------------------------------------------------------------------------------------
def hbox(parent,expand=True,fill=True,padding=0):
    frm=gtk.Frame()
    box=gtk.HBox()
    box.set_size_request(100,100)
    frm.add(box)
    parent.pack_start(frm,expand,fill,padding)
    return box

def vbox(parent,expand=True,fill=True,padding=0):
    frm=gtk.Frame()
    box=gtk.VBox()
    box.set_size_request(100,100)
    frm.add(box)
    parent.pack_start(frm,expand,fill,padding)
    return box

def xhbox(parent,expand=True,fill=True,padding=0):
    box=gtk.HBox()
    box.set_size_request(100,100)
    parent.pack_start(box,expand,fill,padding)
    return box

def xvbox(parent,expand=True,fill=True,padding=0):
    box=gtk.VBox()
    box.set_size_request(100,100)
    parent.pack_start(box,expand,fill,padding)
    return box

# sajat boxok
# ideiglenesen meretet kap
# ideiglenesen bordert kap
# fejleszteskor latszodjon, hol van


#-----------------------------------------------------------------------------------------
def main_window():

    window=gtk.Window()
    window.set_title(VERSION)
    window.set_icon(draw_icon.pixbuf())
    window.connect("destroy",gtk.main_quit)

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
    css="""
    window {
        background-color: #b8b8b8;
    }

    button {
        color: #000000;
        background: #e0e0e0;
        padding: 10px;
        margin: 5px;
    }
    """
    css_provider.load_from_data(css)
    #css_provider.load_from_path('amoeba.css')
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
    hbox_bestline.add(lab:=gtk.Label())
    lab.set_text("Best line: ")
    lab.set_use_markup(True)

    hbox_table=hbox(vboxlef)
    hbox_table.add(area:=gtk.DrawingArea())
    area.set_size_request(CELLSIZE*(TABLESIZE+1)+20,CELLSIZE*(TABLESIZE+1)+20)
    area.connect("draw",cb_draw)
    area.connect("button_press_event",cb_button_press)
    area.connect("button_release_event",cb_button_release)
    area.connect("motion_notify_event",cb_motion_notify)
    mask=area.get_events()
    mask|=256   # GDK_BUTTON_PRESS_MASK         # hol vannak ezek a konstansok
    mask|=512   # GDK_BUTTON_RELEASE_MASK
   #mask|=4     # GDK_POINTER_MOTION_MASK
    area.set_events(mask)

    hbox_foot=hbox(vboxlef)
    vbox_move=vbox(hbox_foot)
    vbox_turn=vbox(hbox_foot)
    vbox_rate=vbox(hbox_foot)
    
    vbox_move.add(gtk.Label("Last move:"))
    vbox_turn.add(gtk.Label("Turn:"))
    vbox_rate.add(gtk.Label("Rating:"))
    

    #=============================
    # vboxsep
    #=============================

    vboxsep.set_size_request(10,-1)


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

    combo.set_active(0)
    combo.connect("changed",cb_power)

    window.show_all()
    gtk.main()


#-----------------------------------------------------------------------------------------
#-----------------------------------------------------------------------------------------
def cb_draw(area,context):
    print("DRAW",area,context)
    drawing_area(area)
    cairo_context(context)
    drawall()


#-----------------------------------------------------------------------------------------
def cb_button_press(area,event):
    #print("BUTTON_PRESS",area,event)

    if( pos:=validpos(event) ):
        but,x,y=pos
        cx=y*TABLESIZE+x
      
        if( but==1 ): #left
            forw(cx)
            drawtop()
            
        elif( but==3 ): #right
            drawclean(True)
            #cell.cells[cx].outc()
    

#-----------------------------------------------------------------------------------------
def cb_button_release(drawing_area,e):
    #nem jon ide
    #print("BUTTON_RELEASE",drawing_area,e)
    pass


#-----------------------------------------------------------------------------------------
def cb_motion_notify(drawing_area,e):
    #nem jon ide
    #print("MOTION_NOTIFY",drawing_area,e)
    pass


#-----------------------------------------------------------------------------------------
def cb_move(button):
    print("MOVE",button)

    cp=True # egyszer mindenkepp

    while( cp and not game_over() ):

        if( movecount()==0 ):
            cell.randomize()
        elif( movecount()==1 ):
            cell.randomize(topcell())

        thinklabel(False)
        drawing_area().set_sensitive(False)
        go_move()
        drawing_area().set_sensitive(True)
        thinklabel(True)
        markmovecount()
        #label_move()
        
        cp=continuous_play()
            

#-----------------------------------------------------------------------------------------
def cb_back(button):
    #print("BACK",button)
    drawclean()
    if( not (cx:=back())==None ):
        drawcell(cx)
        drawtop()


#-----------------------------------------------------------------------------------------
def cb_forward(button):
    #print("FORWARD",button)
    drawclean()
    if( not (cx:=forw())==None ):
        drawcell(cx)
    drawtop()

#-----------------------------------------------------------------------------------------
def cb_recalc(button):
    print("RECALC",button)
    pass


#-----------------------------------------------------------------------------------------
def cb_new(button):
    print("NEW",button)
    pass


#-----------------------------------------------------------------------------------------
def cb_load(button):
    print("LOAD",button)
    pass

#-----------------------------------------------------------------------------------------
def cb_save(button):
    print("SAVE",button)
    pass


#-----------------------------------------------------------------------------------------
def cb_info(button):
    print("INFO",button)
    pass


#-----------------------------------------------------------------------------------------
def cb_power(button):
    print("POWER",button)
    pass


#-----------------------------------------------------------------------------------------
#-----------------------------------------------------------------------------------------
def button_with_mnemonic_from_stock(labtxt,stock_id,cb=None):
    box=gtk.HBox()
    box.set_border_width(2)
    image=gtk.Image.new_from_stock(stock_id,3)
    label=gtk.Label(labtxt)
    label.set_use_underline(True)
    box.pack_start(image,0,0,3)
    box.pack_start(label,0,0,3)
    button=gtk.Button()
    button.add(box)
    if( not cb==None ):
        button.connect("clicked",cb)

    return button


#-----------------------------------------------------------------------------------------
def label_move():

    lab=label_move.label
    mov=movecount()
    top=topcell()

    if( not top==None ):
        x="XXX "#pos2rc(top)
        lab.set_markup( "Last move: <b>"+str(mov)+":"+x+"</b>" )
        lab.set_use_markup(True)
    else:
        lab.set_text( "Last move: <b>"+str(mov)+"</b>" )

    lab.show_all()

    return label_move.label

label_move.label=gtk.Label("Last move:")


#-----------------------------------------------------------------------------------------
def validpos(event):

    x,y=event.get_coords()
    flg,but=gdk.EventButton.get_button(event) 
    #flg mindig True, but=1,2,3 -- bal,közép,jobb

    x-=ORIGO_X; ix=int(x/CELLSIZE)
    y-=ORIGO_Y; iy=int(y/CELLSIZE)

    if( ix<0 or TABLESIZE<=ix ):
        return None

    elif( iy<0 or TABLESIZE<=iy ):
        return None

    elif( figure(iy*TABLESIZE+ix)!=0 ):
        return None

    elif(abs(x-(ix+0.5)*CELLSIZE)>CELLSIZE/3):
        return None

    elif(abs(y-(iy+0.5)*CELLSIZE)>CELLSIZE/3):
        return None

    return (but,ix,iy)


#-----------------------------------------------------------------------------------------
