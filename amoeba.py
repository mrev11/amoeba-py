#!/bin/python


from mod_gtk_proxy      import gtk
from mod_cell           import cell
from mod_amoeba_gui     import main_window

import mod_sigint

cell.classinit()
main_window().show_all()
gtk.main()

