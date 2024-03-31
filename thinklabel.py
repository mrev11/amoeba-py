print(__name__)


from gtk_proxy  import gtk
from gtk_proxy  import gdk

from twostatlab import *


def thinklabel(arg=None):
    if( arg==None ):
        return thinklabel.label
    else:
        #print("thinklabel",arg)
        thinklabel.label.set_state(arg)


thinklabel.label=twostatelabel(True,"Ready","Think")


# True  : "Ready", green
# False : "Think", red
