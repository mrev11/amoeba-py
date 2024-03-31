print(__name__)



import traceback
import sys
import signal


def sigint(signum=signal.SIGINT, frame=None):
    traceback.print_stack()
    sys.exit()


signal.signal(signal.SIGINT,sigint)

