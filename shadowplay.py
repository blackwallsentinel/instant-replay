import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


import psutil

def list_user_processes():
    user_processes = []
    for proc in psutil.process_iter(attrs=["pid", "name", "username"]):
        try:
            process_info = proc.info
            # Filtrer les processus par utilisateur
            if process_info["username"] and "SYSTEM" not in process_info["username"]:
                user_processes.append(process_info["name"])
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
    
    return user_processes


listofexe = list_user_processes()
print(listofexe)
games = ["Cyberpunk2077", ]
OBS_DEST_PATH = os.path.join("D:", "buff")

if any("Cyberpunk2077" in exe for exe in listofexe):
    print("Cyberpunk 2077 is running")


#if two games are found, chosse the one who is in the foreground

