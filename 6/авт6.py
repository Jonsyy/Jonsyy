import os
from datetime import datetime

backup_dir = "backups14"

if not os.path.exists(backup_dir):
    os.mkdir(backup_dir)
    print(f"'{backup_dir}' каталогы құрылды.")
else:
    print(f"'{backup_dir}' каталогы бар.")
    items = os.listdir(backup_dir)
    if items:
        print("Каталог ішіндегі файлдар мен папкалар:")
        for item in items:
            print("-", item)
    else:
        print("Каталог бос.")

filename = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
filepath = os.path.join(backup_dir, filename)

with open(filepath, "w", encoding="utf-8") as f:
    f.write("Бұл резервтік файлдың үлгісі.\n")

print(f"Жаңа '{filename}' файлы қосылды.")