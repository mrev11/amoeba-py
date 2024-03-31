print(__name__)

import sys
import signal
import traceback


def sigint(signum=signal.SIGINT, frame=None):
    traceback.print_stack()
    sys.exit()


signal.signal(signal.SIGINT,sigint)

