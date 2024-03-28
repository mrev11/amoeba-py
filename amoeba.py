#!/bin/python

from gtk_proxy  import gtk
from cell       import cell
from amoeba_gui import main_window

cell.classinit()
main_window().show_all()
gtk.main()

