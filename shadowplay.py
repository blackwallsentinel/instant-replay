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
OBS_DEST_PATH = os.path.join("D:", "buff")
GAMES = [("Cyberpunk2077", "Cyberpunk 2077" ),
         ("Yakuza0", "Yakuza 0"),
         ("EoCApp", "Divinity Original Sin 1 & 2"),
         ("MCC-Win64-Shipping","Halo The Master Chief Collection"),
         ]

class MyHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        
        print(f"File created: {event.src_path}")
        listofexe = list_user_processes()
        print()
        for game in GAMES:
            print(game)
            print(listofexe)  
            if any(game[0] in exe for exe in listofexe):
                print(f"{game} is running")
                filename = os.path.basename(event.src_path)
                dest_dir = os.path.join(OBS_DEST_PATH, game[1])
                os.makedirs(dest_dir, exist_ok=True)
                dest_path = os.path.join(dest_dir, filename)
                print(f"Moving file: {event.src_path} to {dest_path}")
                os.rename(event.src_path, dest_path)


event_handler = MyHandler()
observer = Observer()
observer.schedule(event_handler, OBS_DEST_PATH, recursive=False)

try:
    observer.start()
    print(f"Watching directory: {OBS_DEST_PATH}")
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()

observer.join()




