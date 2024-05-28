print(__name__)

from    mod_pvalue  import *
from    link        import symtab

#-----------------------------------------------------------------------------------------
def label_rate():
    label=symtab.gui.lab_rate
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

    label.set_markup( " Rating: <b>"+rating+recalc+"</b>" )

#-----------------------------------------------------------------------------------------
