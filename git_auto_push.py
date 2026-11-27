import os
import datetime

FOLDER_PATH = r"D:\Data Science\Excel"  # <<== Apne folder ka path daal yaha

os.chdir(FOLDER_PATH)

# Git commands
os.system("git add .")
os.system('git commit -m "Auto-update on ' + str(datetime.datetime.now()) + '"')
os.system("git push origin main")
