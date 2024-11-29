import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

import os
games = ["Cyberpunk2077", ]
OBS_DEST_PATH = os.path.join("D:", "buff")

def get_current_process_list():
    return [i.split('.')[0] for i in os.popen('tasklist').read().splitlines()]

print( get_current_process_list())
listofexe = get_current_process_list()
if any("Cyberpunk2077" in exe for exe in listofexe):
    print("Cyberpunk 2077 is running")
#if two games are found, chosse the one who is in the foreground

