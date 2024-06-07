#!/bin/python

import sys
import os
print(sys.version)
wd=os.getcwd()
sys.path.insert(0, os.path.join(wd,"cellp")) # ha nincs mod_cell.so, akkor ezt veszi
sys.path.insert(0, os.path.join(wd,"cell"))  # eloszor itt keresi mod_cell.so-t
print(sys.path)


from  mod_gtk_proxy  import gtk,gdk

import link
#link.load.debug=True

link.load( "mod_cell          " ,  "cell          ")     
link.load( "mod_options       " ,  "opt           ")     

link.load( "mod_amoeba_gui    " ,  "gui           ")     
link.load( "mod_bestline      " ,  "bestline      ")     
link.load( "mod_box           " ,  "box           ")     
link.load( "mod_button        " ,  "button        ")     
link.load( "mod_color         " ,  "color         ")     
link.load( "mod_css           " ,  "css           ")     
link.load( "mod_draw_cell     " ,  "draw_cell     ")     
link.load( "mod_draw_circle   " ,  "draw_circle   ")     
link.load( "mod_draw_ctx      " ,  "draw_ctx      ")     
link.load( "mod_draw_icon     " ,  "draw_icon     ")     
link.load( "mod_draw          " ,  "draw          ")     
link.load( "mod_draw_table    " ,  "draw_table    ")     
link.load( "mod_game_over     " ,  "game_over     ")     
link.load( "mod_go            " ,  "go            ")     
link.load( "mod_gtk_proxy     " ,  "gtk_proxy     ")     
link.load( "mod_infolevel     " ,  "infolevel     ")     
link.load( "mod_label_move    " ,  "gui           ")     
link.load( "mod_label_rate    " ,  "gui           ")     
link.load( "mod_label_turn    " ,  "gui           ")     
link.load( "mod_load          " ,  "load          ")     
link.load( "mod_memo          " ,  "memo          ")     
link.load( "mod_minimax       " ,  "minimax       ")     
link.load( "mod_pos2rc        " ,  "pos2rc        ")     
link.load( "mod_power         " ,  "power         ")     
link.load( "mod_pow           " ,  "pow           ")     
link.load( "mod_pvalue        " ,  "pvalue        ")     
link.load( "mod_rating        " ,  "rating        ")     
link.load( "mod_save          " ,  "save          ")     
link.load( "mod_sigint        " ,  "sigint        ")     
link.load( "mod_sizes         " ,  "size          ")     
link.load( "mod_thinklabel    " ,  "thinklabel    ")     
link.load( "mod_total_nodes   " ,  "total_nodes   ")     
link.load( "mod_twostatlab    " ,  "twostatlab    ")     
link.load( "mod_validpos      " ,  "validpos      ")     
link.load( "mod_version       " ,  "version       ")     

#link.symtab()
link.symtab.opt.data()
link.symtab.power.data()

link.symtab.cell.cell_classinit()
link.symtab.gui.main_window().show_all()

sys.stdout.flush()

if( link.symtab.opt.data.amoebafile ):
    link.symtab.load.loadfile( link.symtab.opt.data.amoebafile )

gtk.main()

