"""
Simple scheduler using threading (no APScheduler)
"""

import threading
import time
from tasks.notifier import check_and_notify

def schedule_tasks():
    """
    Schedule check_and_notify every 60 seconds
    """
    def run_periodically(interval, func):
        while True:
            func()
            time.sleep(interval)

    thread = threading.Thread(target=run_periodically, args=(60, check_and_notify))
    thread.daemon = True  # so it stops when main program exits
    thread.start()
