import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import psutil
import shutil

def list_user_processes():
    user_processes = []
    for proc in psutil.process_iter(attrs=["pid", "name", "username"]):
        try:
            process_info = proc.info
            
            if process_info["username"] and "SYSTEM" not in process_info["username"]:
                user_processes.append(process_info["name"])
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
    
    return user_processes

OBS_DEST_PATH = ""
try:
    with open("path.txt","r") as f:
        OBS_DEST_PATH = f.read().strip()
except FileNotFoundError:
    from tkinter import Tk
    from tkinter.filedialog import askdirectory
    root = Tk()
    root.withdraw()
    OBS_DEST_PATH = askdirectory(title="Select the path to the directory where OBS will write video files")
    with open("path.txt","w") as f:
        f.write(OBS_DEST_PATH)
os.makedirs(OBS_DEST_PATH, exist_ok=True)

GAMES = [
         ("Cyberpunk2077", "Cyberpunk 2077"),
         ("Yakuza0", "Yakuza 0"),
         ("EoCApp", "Divinity Original Sin 1 & 2"),
         ("MCC-Win64-Shipping","Halo The Master Chief Collection"),
         ("DCS","DCS World"),
         ('DAOrigins', "Dragon Age Origins"),
         ('wow', "World of Warcraft"),
         ('likeadragon8',"Like a Dragon Infinite Wealth"),
         ('RDR2', "Red Dead Redemption 2"),
         ('likeadragongaiden', "Like a Dragon Gaiden The Man Who Erased His Name"),
         ('bg3', 'Baldur\'s Gate 3'),
         ('YakuzaLikeADragon', "Yakuza Like a Dragon"),
         ('Fallout4', "Fallout 4"),
         ('MonsterHunterRise', "Monster Hunter Rise"),
         ('MassEffect', "Mass Effect"),
         ('MassEffect3', "Mass Effect 3"),
         ('MassEffect2', "Mass Effect 2"),
         ('DDDA', "Dragon's Dogma Dark Arisen"),
         ("ShadowOfMordor", "Shadow of Mordor"),
         ("Skyrim", "Skyrim"),
         ("SkyrimSE", "Skyrim Special Edition"),
         ("witcher3", "The Witcher 3 Wild Hunt"),
         ("witcher2", "The Witcher 2 Assasin of Kings"),
         ]
try:
    with open("games.txt", "r") as f:
        for line in f:
            values = line.strip().split("|")
            GAMES.append((values[0].strip(), values[1].strip()))
except Exception as e:
    print(f"An error occurred while reading the file: {e}")


GAMES.sort()

VIDEO_FORMATS = [
    ".mp4", ".mkv", ".flv", ".avi", ".mov", ".wmv", ".m4v", ".webm",
    ".mpeg", ".mpg", ".3gp", ".3g2", ".m2ts", ".mts", ".vob", ".ogv",
    ".ts", ".m2v", ".m2p", ".m2t", ".m2b", ".m2f", ".m2m", ".m2o",
    ]

class MyHandler(FileSystemEventHandler):
    def on_created(self, event):
        print(event.src_path)
        print(type(event.src_path))
        
        if event.is_directory:
            return
        if not any(event.src_path.endswith(fmt) for fmt in VIDEO_FORMATS):
            return
        
        print(f"File created: {event.src_path}")
       
        listofexe = list_user_processes()
        print(listofexe)
        for game in GAMES:
            print(game)
            if any(game[0] in exe for exe in listofexe):
                try:
                    print(f"{game} is running")
                    filename = os.path.basename(event.src_path)
                    _, file_extension = os.path.splitext(filename)
                    rename = input("Do you want to rename the file ? (leave blank if not )\n new filename: ")
                    print(rename)
                    if rename :
                        filename = rename  + file_extension
                    dest_dir = os.path.join(OBS_DEST_PATH, game[1])
                    os.makedirs(dest_dir, exist_ok=True)
                    dest_path = os.path.join(dest_dir, filename)
                    print(f"Moving file: {event.src_path} to {dest_path}")
                    shutil.move(event.src_path, dest_path)
                    print(f"File moved ! : {event.src_path} to {dest_path}")
                except FileNotFoundError:
                    print(f"File not found: {event.src_path}")
                except PermissionError:
                    print(f"Permission denied: {event.src_path}")

event_handler = MyHandler()
observer = Observer()
observer.schedule(event_handler, OBS_DEST_PATH, recursive=False)

try:
    observer.start()
    print( "Instant Replay Sort by "+ "\033[91m" + "BWS" + "\033[0m" + "  -  \033[94m" + "https://github.com/blackwallsentinel" + "\033[0m" )
    print("Note : You can extend the list of games by adding them to the games.txt file \n Format : <name of game executable> | <name of the game>")
    print(f"Watching directory: {OBS_DEST_PATH}")
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()

observer.join()




