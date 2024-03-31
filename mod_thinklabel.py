print(__name__)


from mod_gtk_proxy      import *
from mod_twostatlab     import *


def thinklabel(arg=None):
    if( arg==None ):
        return thinklabel.label
    else:
        #print("thinklabel",arg)
        thinklabel.label.set_state(arg)


thinklabel.label=twostatelabel(True,"Ready","Think")


# True  : "Ready", green
# False : "Think", red
