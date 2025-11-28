import os
import subprocess
from datetime import datetime

LOG_FILE = "log.txt"

def log_action(message):
    """Әрекетті log.txt файлына жазу"""
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {message}\n")

def check_free_space(path):
    try:
        stat = os.statvfs(path)
        free_bytes = stat.f_bavail * stat.f_frsize   
        free_gb = free_bytes / (1024**3)            
        print(f"📂 {path} қалтасында бос орын: {free_gb:.2f} GB")
        log_action(f"{path} қалтасында бос орын: {free_gb:.2f} GB")
    except Exception as e:
        print(f"❌ Қате: {e}")
        log_action(f"Қате: {e}")

def run_shell_command(cmd):
    """Shell-команданы орындау"""
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        if result.returncode == 0:
            print("🔧 Команда нәтижесі:\n", result.stdout)
            log_action(f"Команда орындалды: {cmd} → {result.stdout.strip()}")
        else:
            print("❌ Команда қатесі:", result.stderr)
            log_action(f"Команда қатесі: {cmd} → {result.stderr.strip()}")
    except Exception as e:
        print(f"❌ Қате: {e}")
        log_action(f"Қате: {e}")

if __name__ == "__main__":
    folder = input("Қалтаның жолын енгізіңіз: ")
    check_free_space(folder)
    run_shell_command("ls" if os.name != "nt" else "dir")
