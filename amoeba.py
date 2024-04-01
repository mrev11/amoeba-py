#!/bin/python

import mod_sigint
import mod_options

from mod_gtk_proxy      import *
from mod_cell           import cell
from mod_amoeba_gui     import main_window

cell.classinit()
main_window().show_all()
gtk.main()

