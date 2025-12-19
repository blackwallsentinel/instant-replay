import psutil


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