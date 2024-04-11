#!/bin/python

import sys
print(sys.version)


import  mod_sigint
import  mod_options         as opt
import  mod_power           as power

from    mod_gtk_proxy       import *
from    mod_cell            import cell
from    mod_amoeba_gui      import main_window
from    mod_load            import loadfile

opt.data()
#power.data()
cell.classinit()
if( opt.data.amoebafile ):
    loadfile(opt.data.amoebafile)
main_window().show_all()
gtk.main()

