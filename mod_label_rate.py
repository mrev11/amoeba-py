print(__name__)

from    mod_gtk_proxy   import  *
from    mod_pvalue      import *
from    link            import symtab

#-----------------------------------------------------------------------------------------
def label_rate():

    hbox_rate=symtab.gui.hbox_rate

    if( label_rate.label==None ):
        label_rate.label=gtk.Label()
        hbox_rate.pack_start(label_rate.label,False,False,0)

    rating=symtab.rating.rating_string()
    recalc=symtab.rating.recalc_string()
    #print("rating>",rating )
    #print("recalc>",recalc )

    if( len(recalc)>0 ):
        pvalue=int(recalc.split("/")[0])
        if( abs(pvalue)>PVALUE_INFIN-100 ):
            recalc="<span color='red'>"+recalc+"</span>"
        else:
            recalc="<span color='green'>"+recalc+"</span>"
        recalc="<span color='#b8b8b8'>!</span>"+recalc #invisible !

    label_rate.label.set_markup( "<b>"+rating+recalc+"</b>" )

label_rate.label=None

#-----------------------------------------------------------------------------------------
