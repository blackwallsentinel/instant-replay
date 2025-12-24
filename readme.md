Instant Replay 
=====================================

The workflow of the app is as is: 
- Watches for the creation of a video file at a configurable path.
- Scans the list of active processes and if a game in the list is running, moves file in the correct game folder.
- Allows renaming and trimming.

Lightweight and 100% offline

- After first usage: modify path and games at will in `path.txt` and `games.txt` 
- add new games to be watched in `games.txt` 
       - `<name of .exe> | <name of folder>` 
- works best with OBS replay buffer setup. https://obsproject.com/forum/resources/how-to-setup-instant-replay-in-obs-studio.613/