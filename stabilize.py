
from gtk_proxy import gtk


def stabilize():
    while(gtk.events_pending()):
        gtk.main_iteration()

